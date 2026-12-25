#!/usr/bin/env python3
"""Compare the README and the docs/ pages with the source, read as an AST.

    python3 docs/check_examples.py            exit 1 on a difference
    python3 docs/check_examples.py --write    rewrite the generated blocks

It never imports the package.
"""
import ast
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PKG = "ovos_pydantic_models"
BASE = (f"{PKG}.message", "OpenVoiceOSMessage")

# Topics that the pages name and that no model has.
NOT_MODELLED = {
    "ovos.listener.wakeword", "ovos.listener.record.started",
    "ovos.listener.record.ended", "ovos.listener.sleep", "ovos.listener.wake",
    "ovos.listener.awoken", "ovos.mic.listen", "ovos.stt.failed",
}


def load_modules():
    modules = {}
    for path in sorted((ROOT / PKG).rglob("*.py")):
        parts = list(path.relative_to(ROOT).with_suffix("").parts)
        if parts[-1] == "__init__":
            parts = parts[:-1]
        mod = {"classes": {}, "imports": {}, "aliases": {}}
        for node in ast.parse(path.read_text()).body:
            if isinstance(node, ast.ClassDef):
                mod["classes"][node.name] = node
            elif isinstance(node, ast.ImportFrom) and node.module:
                for alias in node.names:
                    mod["imports"][alias.asname or alias.name] = (node.module, alias.name)
            elif (isinstance(node, ast.Assign) and isinstance(node.value, ast.Name)
                  and isinstance(node.targets[0], ast.Name)):
                mod["aliases"][node.targets[0].id] = node.value.id
        modules[".".join(parts)] = mod
    return modules


MODULES = load_modules()


def resolve(module, name):
    """Return (defining module, class name) for a name seen in a module, or None."""
    mod = MODULES.get(module)
    if mod is None:
        return None
    if name in mod["classes"]:
        return module, name
    if name in mod["aliases"]:
        return resolve(module, mod["aliases"][name])
    if name in mod["imports"]:
        return resolve(*mod["imports"][name])
    return None


def node_of(key):
    return MODULES[key[0]]["classes"][key[1]]


def bases(key):
    out = []
    for base in node_of(key).bases:
        if isinstance(base, ast.Name):
            found = resolve(key[0], base.id)
            out.append(found if found else base.id)
    return out


def inherits(key, target):
    return key == target or any(
        b == target or (isinstance(b, tuple) and inherits(b, target)) for b in bases(key))


def extra_allow(key):
    node = node_of(key)
    for kw in node.keywords:
        if kw.arg == "extra" and ast.literal_eval(kw.value) == "allow":
            return True
    for item in node.body:
        if (isinstance(item, ast.Assign) and isinstance(item.value, ast.Call)
                and item.targets[0].id == "model_config"):
            for kw in item.value.keywords:
                if kw.arg == "extra" and ast.literal_eval(kw.value) == "allow":
                    return True
    return any(extra_allow(b) for b in bases(key) if isinstance(b, tuple))


def field_of(item):
    """Describe one annotated assignment: type, required, default, alias, description."""
    value = item.value
    info = {"type": ast.unparse(item.annotation), "required": False,
            "default": None, "alias": None, "description": ""}
    if value is None:
        info["required"] = True
    elif isinstance(value, ast.Call) and ast.unparse(value.func) == "Field":
        kws = {kw.arg: kw.value for kw in value.keywords}
        if "description" in kws:
            info["description"] = ast.literal_eval(kws["description"])
        if "alias" in kws:
            info["alias"] = ast.literal_eval(kws["alias"])
        first = value.args[0] if value.args else kws.get("default")
        if "default_factory" in kws:
            factory = kws["default_factory"]
            if isinstance(factory, ast.Lambda):
                info["default"] = ast.unparse(factory.body)
            else:
                name = ast.unparse(factory)
                info["default"] = {"list": "[]", "dict": "{}"}.get(name, f"{name}()")
        elif first is None or (isinstance(first, ast.Constant) and first.value is Ellipsis):
            info["required"] = True
        else:
            info["default"] = ast.unparse(first)
    else:
        info["default"] = ast.unparse(value)
    return info


def fields(key):
    out = {}
    for base in bases(key):
        if isinstance(base, tuple):
            out.update(fields(base))
    for item in node_of(key).body:
        if isinstance(item, ast.AnnAssign) and item.target.id != "model_config":
            out[item.target.id] = field_of(item)
    return out


def enum_members(key):
    return {item.targets[0].id: ast.literal_eval(item.value)
            for item in node_of(key).body
            if isinstance(item, ast.Assign) and isinstance(item.value, ast.Constant)}


ALL_CLASSES = [(m, c) for m, mod in sorted(MODULES.items()) for c in mod["classes"]]
MESSAGES = [k for k in ALL_CLASSES if k != BASE and inherits(k, BASE)]
ENUMS = [k for k in ALL_CLASSES
         if any(b in ("Enum", "IntEnum") for b in bases(k))]


def top_level_names():
    names = {}
    for local in list(MODULES[PKG]["imports"]) + list(MODULES[PKG]["aliases"]):
        key = resolve(PKG, local)
        if key:
            names.setdefault(key, []).append(local)
    return names


TOP = top_level_names()


def topic(key):
    """Return (topic text, is dynamic)."""
    info = fields(key)["message_type"]
    if not info["required"]:
        return ast.literal_eval(info["default"]), False
    doc = ast.get_docstring(node_of(key)) or ""
    found = (re.search(r"Dynamic message type:\s+`([^`]+)`", doc)
             or re.search(r"'([^']*)'", info["description"]))
    return found.group(1), True


def topic_cell(key):
    text, dynamic = topic(key)
    if not dynamic:
        return f"`{text}`"
    return f"`{text}` (dynamic)"


def data_key(key):
    annotation = fields(key)["data"]["type"]
    annotation = re.sub(r"^Optional\[(.*)\]$", r"\1", annotation)
    return resolve(key[0], annotation)


def ticks(names):
    return ", ".join(f"`{n}`" for n in names) or "-"


def data_cells(key):
    data = data_key(key)
    if data is None:
        return "-", "free dictionary"
    info = fields(data)
    required = [n for n, f in info.items() if f["required"]]
    optional = ticks(n for n, f in info.items() if not f["required"])
    if extra_allow(data):
        optional = "other keys" if optional == "-" else f"{optional}, other keys"
    return ticks(required), optional


def top_cell(key):
    names = TOP.get(key)
    if not names:
        return "no"
    if key[1] in names:
        return "yes"
    return f"as `{names[0]}`"


def short(module):
    return module.removeprefix(PKG + ".")


def table(header, rows):
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(lines)


def block_messages():
    out = []
    for module in sorted(MODULES):
        keys = [k for k in MESSAGES if k[0] == module]
        if not keys:
            continue
        rows = [[topic_cell(k), f"`{k[1]}`", *data_cells(k), top_cell(k)] for k in keys]
        out.append(f"### `{short(module)}`\n\n" + table(
            ["Message type", "Class", "Required data", "Optional data", "Top level"], rows))
    return "\n\n".join(out)


def block_shared():
    by_name, by_topic = {}, {}
    for module, name in ALL_CLASSES:
        by_name.setdefault(name, []).append(module)
    for key in MESSAGES:
        by_topic.setdefault(topic(key)[0], []).append(key)
    name_rows = []
    for name, modules in sorted(by_name.items()):
        if len(modules) > 1:
            top = [short(k[0]) for k in TOP if k[1] == name and k[0] in modules
                   and name in TOP[k]]
            name_rows.append([f"`{name}`", ticks(short(m) for m in modules), ticks(top)])
    topic_rows = [
        [f"`{t}`", ", ".join(f"`{short(m)}.{c}`" for m, c in keys)]
        for t, keys in sorted(by_topic.items()) if len(keys) > 1]
    return ("### Class names that two modules define\n\n"
            + table(["Class name", "Modules", "Module of the top-level name"], name_rows)
            + "\n\n### Message types with more than one class\n\n"
            + table(["Message type", "Classes"], topic_rows))


def block_enums():
    rows = []
    for key in ENUMS:
        values = ", ".join(f"`{k}` = `{v!r}`" for k, v in enum_members(key).items())
        rows.append([f"`{key[1]}`", f"`{short(key[0])}`", values, top_cell(key)])
    return table(["Enum", "Module", "Values", "Top level"], rows)


def block_status():
    tree = ast.parse((ROOT / "tools" / "generate_site.py").read_text())
    sets = {node.targets[0].id: ast.literal_eval(node.value) for node in tree.body
            if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)
            and node.targets[0].id.endswith("_SUBSYSTEMS")}
    rows = [[label, ticks(sorted(sets[f"{label.upper()}_SUBSYSTEMS"]))]
            for label in ("Deprecated", "Beta", "Legacy")]
    return table(["Mark", "Modules"], rows)


# The docs gate refuses these words, and some field descriptions in the source have them.
REWORD = (("currently ", ""), ("this session", "the session"))


def block_fields(name):
    keys = [k for k in ALL_CLASSES if k[1] == name]
    if len(keys) != 1:
        raise SystemExit(f"fields block: {name} names {len(keys)} classes")
    rows = []
    for field, info in fields(keys[0]).items():
        default = "required" if info["required"] else f"`{info['default']}`"
        description = info["description"]
        for phrase, plain in REWORD:
            description = description.replace(phrase, plain)
        rows.append([f"`{field}`", f"`{info['type']}`", default, description])
    return table(["Field", "Type", "Default", "Description"], rows)


def block(name):
    if name.startswith("fields "):
        return block_fields(name.split()[1])
    return {"messages": block_messages, "shared-names": block_shared,
            "enums": block_enums, "status": block_status}[name]()


GENERATED = re.compile(r"(<!-- generated: ([^>]+?) -->\n)(.*?)(<!-- end generated -->)", re.S)
FENCE = re.compile(r"^```(\w*)\n(.*?)^```", re.S | re.M)
errors = []
counts = {}


def count(what, n=1):
    counts[what] = counts.get(what, 0) + n


def check_blocks(page, text, write):
    def replace(match):
        fresh = block(match.group(2)) + "\n"
        count("generated blocks")
        if fresh != match.group(3) and not write:
            errors.append(f"{page}: generated block '{match.group(2)}' differs from the source")
        return match.group(1) + (fresh if write else match.group(3)) + match.group(4)
    return GENERATED.sub(replace, text)


def check_python(page, code):
    tree = ast.parse(code)
    count("python examples")
    names, instances = {}, {}
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module.split(".")[0] == PKG:
            for alias in node.names:
                key = resolve(node.module, alias.name)
                if key is None:
                    errors.append(f"{page}: {node.module} has no {alias.name}")
                names[alias.asname or alias.name] = key
                count("imported names")
    guarded = {id(n) for t in ast.walk(tree) if isinstance(t, ast.Try) for n in ast.walk(t)}
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            key = names.get(node.func.id)
            if not key or key in ENUMS:
                continue
            info = fields(key)
            given = {kw.arg for kw in node.keywords}
            count("constructor calls")
            if not extra_allow(key):
                for extra in sorted(given - set(info) - {None}):
                    errors.append(f"{page}: {key[1]} has no field {extra}")
            if not node.args and None not in given and id(node) not in guarded:
                for field, f in info.items():
                    if f["required"] and field not in given:
                        errors.append(f"{page}: {key[1]} needs {field}")
        elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
            key = names.get(node.value.id)
            if key and key in ENUMS and node.attr not in enum_members(key):
                errors.append(f"{page}: {key[1]} has no member {node.attr}")
    for node in tree.body:
        if (isinstance(node, ast.Assign) and isinstance(node.value, ast.Call)
                and isinstance(node.value.func, ast.Name) and names.get(node.value.func.id)):
            instances[node.targets[0].id] = names[node.value.func.id]
    for var, value in re.findall(r"^print\((\w+)\.message_type\)\s*#\s*(\S+)", code, re.M):
        if var in instances:
            count("printed message types")
            if topic(instances[var])[0] != value:
                errors.append(f"{page}: {var}.message_type is not {value}")


def check_text(page, text):
    prose = FENCE.sub("", GENERATED.sub("", text))
    prose = re.sub(r"<!--.*?-->", "", prose, flags=re.S)
    class_names = {c for _, c in ALL_CLASSES} | set(MODULES[PKG]["imports"])
    topics = {topic(k)[0] for k in MESSAGES}
    prefixes = {re.split(r"[.:]", t)[0] for t in topics if not t.startswith("{")}
    for token in re.findall(r"`([^`\n]+)`", prose):
        if re.fullmatch(r"[A-Z]\w+(Message|Data)", token):
            count("class names in text")
            if token not in class_names:
                errors.append(f"{page}: no class {token}")
        elif (re.fullmatch(r"[\w{}-]+([.:][\w{}-]+)+", token)
              and (re.split(r"[.:]", token)[0] in prefixes or token.startswith("{"))
              and f"{PKG}.{token}" not in MODULES):
            count("message types in text")
            if token not in topics and token not in NOT_MODELLED:
                errors.append(f"{page}: no model for {token}")
    for token in sorted(NOT_MODELLED & topics):
        errors.append(f"{token} has a model; remove it from NOT_MODELLED")
    for line in prose.splitlines():
        if not line.startswith("|"):
            continue
        found = {}
        for name in re.findall(r"`(\w+Message)`", line):
            exported = resolve(PKG, name)
            keys = [exported] if exported else [k for k in MESSAGES if k[1] == name]
            found[name] = {topic(k)[0] for k in keys}
        written = {t for t in re.findall(r"`([^`]+)`", line) if t in topics}
        if found and written:
            count("table rows with class and message type")
            for name, own in found.items():
                if not own & written:
                    errors.append(f"{page}: {name} does not have the message type in its row")
            for extra in sorted(written - set().union(*found.values())):
                errors.append(f"{page}: no class in the row has the message type {extra}")


def check_install(page, text):
    project = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["name"]
    for line in re.findall(r"^uv pip install (.*)$", text, re.M):
        count("install lines")
        package = line.split()[-1]
        if package not in (project, "ovos-bus-client", '".[dev]"'):
            errors.append(f"{page}: unexpected package {package}")


def check_alias():
    """The developer guide says that no subclass reads the frame key "type"."""
    for key in MESSAGES:
        count("subclasses checked for the alias")
        if fields(key)["message_type"]["alias"] or extra_allow(key):
            errors.append(f"docs/developer-guide.md: {short(key[0])}.{key[1]} "
                          "can read or keep the key 'type'")


def main():
    write = "--write" in sys.argv[1:]
    pages = [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]
    for path in pages:
        page = path.relative_to(ROOT)
        text = path.read_text()
        fresh = check_blocks(page, text, write)
        if write and fresh != text:
            path.write_text(fresh)
            print(f"wrote {page}")
        for lang, code in FENCE.findall(fresh):
            if lang == "python":
                check_python(page, code)
        check_text(page, fresh)
        check_install(page, fresh)
    check_alias()
    print(f"pages: {len(pages)}, modules: {len(MODULES)}, message classes: {len(MESSAGES)}, "
          f"enums: {len(ENUMS)}")
    print(", ".join(f"{what}: {n}" for what, n in sorted(counts.items())))
    for error in errors:
        print("DIFF", error)
    print(f"differences: {len(errors)}")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
