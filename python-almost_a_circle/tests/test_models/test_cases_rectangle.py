#!/usr/bin/python3
"""Unittests for the exact Rectangle cases listed in the project checks."""
import io
import os
import unittest
from contextlib import redirect_stdout
from models.base import Base
from models.rectangle import Rectangle


class TestRectangleCases(unittest.TestCase):
    """Exact Rectangle cases."""

    def setUp(self):
        """Reset the object counter before each test."""
        Base._Base__nb_objects = 0

    def tearDown(self):
        """Remove JSON files created by the tests."""
        if os.path.exists("Rectangle.json"):
            os.remove("Rectangle.json")

    def out(self, r):
        """Return what r.display() prints."""
        buf = io.StringIO()
        with redirect_stdout(buf):
            r.display()
        return buf.getvalue()

    def test_valid(self):
        self.assertEqual(Rectangle(1, 2).width, 1)
        self.assertEqual(Rectangle(1, 2, 3).x, 3)
        self.assertEqual(Rectangle(1, 2, 3, 4).y, 4)
        self.assertEqual(Rectangle(1, 2, 3, 4, 5).id, 5)

    def test_type_errors(self):
        with self.assertRaises(TypeError):
            Rectangle("1", 2)
        with self.assertRaises(TypeError):
            Rectangle(1, "2")
        with self.assertRaises(TypeError):
            Rectangle(1, 2, "3")
        with self.assertRaises(TypeError):
            Rectangle(1, 2, 3, "4")

    def test_value_errors(self):
        with self.assertRaises(ValueError):
            Rectangle(-1, 2)
        with self.assertRaises(ValueError):
            Rectangle(1, -2)
        with self.assertRaises(ValueError):
            Rectangle(0, 2)
        with self.assertRaises(ValueError):
            Rectangle(1, 0)
        with self.assertRaises(ValueError):
            Rectangle(1, 2, -3)
        with self.assertRaises(ValueError):
            Rectangle(1, 2, 3, -4)

    def test_area(self):
        self.assertEqual(Rectangle(1, 2).area(), 2)

    def test_str(self):
        self.assertEqual(Rectangle(1, 2, 3, 4, 5).__str__(),
                         "[Rectangle] (5) 3/4 - 1/2")

    def test_display_without_x_and_y(self):
        self.assertEqual(self.out(Rectangle(2, 2)), "##\n##\n")

    def test_display_without_y(self):
        self.assertEqual(self.out(Rectangle(2, 2, 1)), " ##\n ##\n")

    def test_display(self):
        self.assertEqual(self.out(Rectangle(2, 2, 1, 1)), "\n ##\n ##\n")

    def test_to_dictionary(self):
        self.assertEqual(Rectangle(1, 2, 3, 4, 5).to_dictionary(),
                         {'id': 5, 'width': 1, 'height': 2, 'x': 3, 'y': 4})

    def test_update_args(self):
        r = Rectangle(10, 10, 10, 10, 10)
        r.update()
        self.assertEqual(r.id, 10)
        r.update(89)
        self.assertEqual(r.id, 89)
        r.update(89, 1)
        self.assertEqual(r.width, 1)
        r.update(89, 1, 2)
        self.assertEqual(r.height, 2)
        r.update(89, 1, 2, 3)
        self.assertEqual(r.x, 3)
        r.update(89, 1, 2, 3, 4)
        self.assertEqual(str(r), "[Rectangle] (89) 3/4 - 1/2")

    def test_update_kwargs(self):
        r = Rectangle(10, 10, 10, 10, 10)
        # update(**{ 'id': 89 })
        r.update(**{'id': 89})
        self.assertEqual(r.id, 89)
        # update(**{ 'id': 89, 'width': 1 })
        r.update(**{'id': 89, 'width': 1})
        self.assertEqual(r.width, 1)
        # update(**{ 'id': 89, 'width': 1, 'height': 2 })
        r.update(**{'id': 89, 'width': 1, 'height': 2})
        self.assertEqual(r.height, 2)
        # update(**{ 'id': 89, 'width': 1, 'height': 2, 'x': 3 })
        r.update(**{'id': 89, 'width': 1, 'height': 2, 'x': 3})
        self.assertEqual(r.x, 3)
        # update(**{ 'id': 89, 'width': 1, 'height': 2, 'x': 3, 'y': 4 })
        r.update(**{'id': 89, 'width': 1, 'height': 2, 'x': 3, 'y': 4})
        self.assertEqual(str(r), "[Rectangle] (89) 3/4 - 1/2")

    def test_create(self):
        # Rectangle.create(**{ 'id': 89 })
        self.assertEqual(Rectangle.create(**{'id': 89}).id, 89)
        # Rectangle.create(**{ 'id': 89, 'width': 1 })
        r = Rectangle.create(**{'id': 89, 'width': 1})
        self.assertEqual(r.width, 1)
        # Rectangle.create(**{ 'id': 89, 'width': 1, 'height': 2 })
        r = Rectangle.create(**{'id': 89, 'width': 1, 'height': 2})
        self.assertEqual(r.height, 2)
        # Rectangle.create(**{ 'id': 89, 'width': 1, 'height': 2, 'x': 3 })
        r = Rectangle.create(**{'id': 89, 'width': 1, 'height': 2, 'x': 3})
        self.assertEqual(r.x, 3)
        # Rectangle.create(**{ 'id': 89, 'width': 1, 'height': 2,
        #                      'x': 3, 'y': 4 })
        r = Rectangle.create(**{'id': 89, 'width': 1, 'height': 2,
                                'x': 3, 'y': 4})
        self.assertEqual(str(r), "[Rectangle] (89) 3/4 - 1/2")

    def test_save_to_file_none(self):
        Rectangle.save_to_file(None)
        with open("Rectangle.json", "r") as f:
            self.assertEqual(f.read(), "[]")

    def test_save_to_file_empty(self):
        Rectangle.save_to_file([])
        with open("Rectangle.json", "r") as f:
            self.assertEqual(f.read(), "[]")

    def test_save_to_file_one(self):
        Rectangle.save_to_file([Rectangle(1, 2)])
        with open("Rectangle.json", "r") as f:
            self.assertEqual(Rectangle.from_json_string(f.read()),
                             [{'id': 1, 'width': 1, 'height': 2,
                               'x': 0, 'y': 0}])

    def test_load_from_file_when_file_doesnt_exist(self):
        self.assertEqual(Rectangle.load_from_file(), [])

    def test_load_from_file_when_file_exists(self):
        Rectangle.save_to_file([Rectangle(1, 2)])
        self.assertEqual(str(Rectangle.load_from_file()[0]),
                         "[Rectangle] (1) 0/0 - 1/2")


if __name__ == "__main__":
    unittest.main()
