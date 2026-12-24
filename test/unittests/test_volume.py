"""The volume messages as the PHAL volume plugins and ovos-skill-volume
send and read them: ``percent`` is a fraction from 0.0 to 1.0."""
import unittest

from pydantic import ValidationError

from ovos_pydantic_models.phal.volume import (
    MycroftVolumeGetResponseMessage, MycroftVolumeSetGuiMessage,
    MycroftVolumeSetMessage)


class TestVolumeFraction(unittest.TestCase):
    def test_a_fraction_is_accepted(self):
        for model, data in ((MycroftVolumeSetMessage, {"percent": 0.5}),
                            (MycroftVolumeSetGuiMessage, {"percent": 0.5}),
                            (MycroftVolumeGetResponseMessage,
                             {"percent": 0.5, "muted": False})):
            with self.subTest(model=model.__name__):
                self.assertEqual(model(data=data).data.percent, 0.5)

    def test_a_number_from_0_to_100_is_refused(self):
        for model in (MycroftVolumeSetMessage, MycroftVolumeSetGuiMessage):
            with self.subTest(model=model.__name__):
                with self.assertRaises(ValidationError):
                    model(data={"percent": 80})


if __name__ == "__main__":
    unittest.main()
