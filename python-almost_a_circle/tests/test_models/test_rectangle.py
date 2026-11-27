#!/usr/bin/python3
"""Unittests for models/rectangle.py."""
import io
import unittest
from contextlib import redirect_stdout
from models.base import Base
from models.rectangle import Rectangle


class TestRectangle(unittest.TestCase):
    """Tests for the Rectangle class."""

    def setUp(self):
        """Reset the object counter before each test."""
        Base._Base__nb_objects = 0

    def capture(self, func):
        """Return what func prints to stdout."""
        out = io.StringIO()
        with redirect_stdout(out):
            func()
        return out.getvalue()

    def test_inherits_base(self):
        self.assertIsInstance(Rectangle(1, 2), Base)

    def test_ids(self):
        self.assertEqual(Rectangle(10, 2).id, 1)
        self.assertEqual(Rectangle(2, 10).id, 2)
        self.assertEqual(Rectangle(10, 2, 0, 0, 12).id, 12)

    def test_attributes(self):
        r = Rectangle(1, 2, 3, 4, 5)
        self.assertEqual((r.width, r.height, r.x, r.y, r.id),
                         (1, 2, 3, 4, 5))

    def test_defaults(self):
        r = Rectangle(1, 2)
        self.assertEqual((r.x, r.y), (0, 0))

    def test_private_attributes(self):
        r = Rectangle(1, 2)
        with self.assertRaises(AttributeError):
            r.__width

    def test_missing_args(self):
        with self.assertRaises(TypeError):
            Rectangle()
        with self.assertRaises(TypeError):
            Rectangle(1)

    def test_too_many_args(self):
        with self.assertRaises(TypeError):
            Rectangle(1, 2, 3, 4, 5, 6)

    def test_width_not_int(self):
        for value in ("1", 1.5, None, [1], {}, True):
            with self.assertRaisesRegex(TypeError,
                                        "width must be an integer"):
                Rectangle(value, 2)

    def test_height_not_int(self):
        with self.assertRaisesRegex(TypeError, "height must be an integer"):
            Rectangle(10, "2")

    def test_x_not_int(self):
        r = Rectangle(10, 2)
        with self.assertRaisesRegex(TypeError, "x must be an integer"):
            r.x = {}

    def test_y_not_int(self):
        with self.assertRaisesRegex(TypeError, "y must be an integer"):
            Rectangle(1, 2, 3, "4")

    def test_width_zero_or_negative(self):
        with self.assertRaisesRegex(ValueError, "width must be > 0"):
            Rectangle(0, 2)
        r = Rectangle(10, 2)
        with self.assertRaisesRegex(ValueError, "width must be > 0"):
            r.width = -10

    def test_height_zero_or_negative(self):
        with self.assertRaisesRegex(ValueError, "height must be > 0"):
            Rectangle(1, 0)
        with self.assertRaisesRegex(ValueError, "height must be > 0"):
            Rectangle(1, -2)

    def test_x_negative(self):
        with self.assertRaisesRegex(ValueError, "x must be >= 0"):
            Rectangle(1, 2, -1)

    def test_y_negative(self):
        with self.assertRaisesRegex(ValueError, "y must be >= 0"):
            Rectangle(10, 2, 3, -1)

    def test_validation_order(self):
        with self.assertRaisesRegex(TypeError, "width"):
            Rectangle("1", "2", "3", "4")
        with self.assertRaisesRegex(TypeError, "height"):
            Rectangle(1, "2", "3", "4")
        with self.assertRaisesRegex(TypeError, "x"):
            Rectangle(1, 2, "3", "4")

    def test_area(self):
        self.assertEqual(Rectangle(3, 2).area(), 6)
        self.assertEqual(Rectangle(2, 10).area(), 20)
        self.assertEqual(Rectangle(8, 7, 0, 0, 12).area(), 56)

    def test_area_with_arg(self):
        with self.assertRaises(TypeError):
            Rectangle(1, 2).area(1)

    def test_display_simple(self):
        self.assertEqual(self.capture(Rectangle(2, 2).display),
                         "##\n##\n")

    def test_display_x_y(self):
        self.assertEqual(self.capture(Rectangle(2, 3, 2, 2).display),
                         "\n\n  ##\n  ##\n  ##\n")

    def test_display_x_only(self):
        self.assertEqual(self.capture(Rectangle(3, 2, 1, 0).display),
                         " ###\n ###\n")

    def test_str(self):
        self.assertEqual(str(Rectangle(4, 6, 2, 1, 12)),
                         "[Rectangle] (12) 2/1 - 4/6")
        self.assertEqual(str(Rectangle(5, 5, 1)),
                         "[Rectangle] (1) 1/0 - 5/5")

    def test_update_args(self):
        r = Rectangle(10, 10, 10, 10)
        r.update(89)
        self.assertEqual(str(r), "[Rectangle] (89) 10/10 - 10/10")
        r.update(89, 2)
        self.assertEqual(str(r), "[Rectangle] (89) 10/10 - 2/10")
        r.update(89, 2, 3)
        self.assertEqual(str(r), "[Rectangle] (89) 10/10 - 2/3")
        r.update(89, 2, 3, 4)
        self.assertEqual(str(r), "[Rectangle] (89) 4/10 - 2/3")
        r.update(89, 2, 3, 4, 5)
        self.assertEqual(str(r), "[Rectangle] (89) 4/5 - 2/3")

    def test_update_kwargs(self):
        r = Rectangle(10, 10, 10, 10)
        r.update(height=1)
        self.assertEqual(str(r), "[Rectangle] (1) 10/10 - 10/1")
        r.update(width=1, x=2)
        self.assertEqual(str(r), "[Rectangle] (1) 2/10 - 1/1")
        r.update(y=1, width=2, x=3, id=89)
        self.assertEqual(str(r), "[Rectangle] (89) 3/1 - 2/1")

    def test_update_args_skip_kwargs(self):
        r = Rectangle(10, 10, 10, 10)
        r.update(5, width=3)
        self.assertEqual(str(r), "[Rectangle] (5) 10/10 - 10/10")

    def test_update_no_args(self):
        r = Rectangle(10, 10, 10, 10)
        r.update()
        self.assertEqual(str(r), "[Rectangle] (1) 10/10 - 10/10")

    def test_update_invalid(self):
        r = Rectangle(10, 10)
        with self.assertRaisesRegex(TypeError, "width must be an integer"):
            r.update(1, "2")
        with self.assertRaisesRegex(ValueError, "height must be > 0"):
            r.update(height=0)

    def test_to_dictionary(self):
        r = Rectangle(10, 2, 1, 9)
        self.assertEqual(r.to_dictionary(),
                         {"id": 1, "width": 10, "height": 2, "x": 1, "y": 9})

    def test_to_dictionary_update(self):
        r1 = Rectangle(10, 2, 1, 9)
        r2 = Rectangle(1, 1)
        r2.update(**r1.to_dictionary())
        self.assertEqual(str(r1), str(r2))
        self.assertFalse(r1 == r2)


if __name__ == "__main__":
    unittest.main()
