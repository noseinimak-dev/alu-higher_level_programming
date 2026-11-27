#!/usr/bin/python3
"""Unittests for models/base.py."""
import json
import os
import unittest
from models.base import Base
from models.rectangle import Rectangle
from models.square import Square


class TestBase(unittest.TestCase):
    """Tests for the Base class."""

    def setUp(self):
        """Reset the object counter before each test."""
        Base._Base__nb_objects = 0

    def tearDown(self):
        """Remove JSON files created by the tests."""
        for name in ("Base.json", "Rectangle.json", "Square.json"):
            if os.path.exists(name):
                os.remove(name)

    def test_auto_id(self):
        self.assertEqual(Base().id, 1)
        self.assertEqual(Base().id, 2)

    def test_given_id(self):
        self.assertEqual(Base(12).id, 12)

    def test_mixed_ids(self):
        b1 = Base()
        b2 = Base(12)
        b3 = Base()
        self.assertEqual((b1.id, b2.id, b3.id), (1, 12, 2))

    def test_none_id(self):
        self.assertEqual(Base(None).id, 1)

    def test_other_type_id(self):
        self.assertEqual(Base("hello").id, "hello")

    def test_nb_objects_private(self):
        with self.assertRaises(AttributeError):
            Base.__nb_objects

    def test_too_many_args(self):
        with self.assertRaises(TypeError):
            Base(1, 2)

    def test_to_json_string_none(self):
        self.assertEqual(Base.to_json_string(None), "[]")

    def test_to_json_string_empty(self):
        self.assertEqual(Base.to_json_string([]), "[]")

    def test_to_json_string(self):
        d = {"id": 1, "width": 2}
        result = Base.to_json_string([d])
        self.assertIsInstance(result, str)
        self.assertEqual(json.loads(result), [d])

    def test_to_json_string_no_arg(self):
        with self.assertRaises(TypeError):
            Base.to_json_string()

    def test_from_json_string_none(self):
        self.assertEqual(Base.from_json_string(None), [])

    def test_from_json_string_empty(self):
        self.assertEqual(Base.from_json_string(""), [])

    def test_from_json_string(self):
        s = '[{"id": 89, "width": 10}]'
        self.assertEqual(Base.from_json_string(s), [{"id": 89, "width": 10}])

    def test_from_json_string_no_arg(self):
        with self.assertRaises(TypeError):
            Base.from_json_string()

    def test_save_to_file_rectangle(self):
        Rectangle.save_to_file([Rectangle(10, 7, 2, 8, 1)])
        with open("Rectangle.json", "r") as f:
            self.assertEqual(json.loads(f.read()),
                             [{"id": 1, "width": 10, "height": 7,
                               "x": 2, "y": 8}])

    def test_save_to_file_square(self):
        Square.save_to_file([Square(5, 1, 2, 3)])
        with open("Square.json", "r") as f:
            self.assertEqual(json.loads(f.read()),
                             [{"id": 3, "size": 5, "x": 1, "y": 2}])

    def test_save_to_file_none(self):
        Rectangle.save_to_file(None)
        with open("Rectangle.json", "r") as f:
            self.assertEqual(f.read(), "[]")

    def test_save_to_file_empty(self):
        Square.save_to_file([])
        with open("Square.json", "r") as f:
            self.assertEqual(f.read(), "[]")

    def test_save_to_file_overwrite(self):
        Rectangle.save_to_file([Rectangle(1, 1)])
        Rectangle.save_to_file([])
        with open("Rectangle.json", "r") as f:
            self.assertEqual(f.read(), "[]")

    def test_create_rectangle(self):
        r1 = Rectangle(3, 5, 1)
        r2 = Rectangle.create(**r1.to_dictionary())
        self.assertEqual(str(r1), str(r2))
        self.assertIsNot(r1, r2)
        self.assertNotEqual(r1, r2)

    def test_create_square(self):
        s1 = Square(3, 1, 2, 7)
        s2 = Square.create(**s1.to_dictionary())
        self.assertEqual(str(s1), str(s2))
        self.assertIsNot(s1, s2)

    def test_load_from_file_missing(self):
        self.assertEqual(Rectangle.load_from_file(), [])
        self.assertEqual(Square.load_from_file(), [])

    def test_load_from_file_rectangle(self):
        r1 = Rectangle(10, 7, 2, 8)
        r2 = Rectangle(2, 4)
        Rectangle.save_to_file([r1, r2])
        output = Rectangle.load_from_file()
        self.assertEqual([str(r) for r in output], [str(r1), str(r2)])
        self.assertIsInstance(output[0], Rectangle)

    def test_load_from_file_square(self):
        s1 = Square(5)
        s2 = Square(7, 9, 1)
        Square.save_to_file([s1, s2])
        output = Square.load_from_file()
        self.assertEqual([str(s) for s in output], [str(s1), str(s2)])
        self.assertIsInstance(output[0], Square)


if __name__ == "__main__":
    unittest.main()
