#!/usr/bin/python3
"""Unittests for the exact Square cases listed in the project checks."""
import os
import unittest
from models.base import Base
from models.square import Square


class TestSquareCases(unittest.TestCase):
    """Exact Square cases."""

    def setUp(self):
        """Reset the object counter before each test."""
        Base._Base__nb_objects = 0

    def tearDown(self):
        """Remove JSON files created by the tests."""
        if os.path.exists("Square.json"):
            os.remove("Square.json")

    def test_valid(self):
        self.assertEqual(Square(1).size, 1)
        self.assertEqual(Square(1, 2).x, 2)
        self.assertEqual(Square(1, 2, 3).y, 3)
        self.assertEqual(Square(1, 2, 3, 4).id, 4)

    def test_type_errors(self):
        with self.assertRaises(TypeError):
            Square("1")
        with self.assertRaises(TypeError):
            Square(1, "2")
        with self.assertRaises(TypeError):
            Square(1, 2, "3")

    def test_value_errors(self):
        with self.assertRaises(ValueError):
            Square(-1)
        with self.assertRaises(ValueError):
            Square(1, -2)
        with self.assertRaises(ValueError):
            Square(1, 2, -3)
        with self.assertRaises(ValueError):
            Square(0)

    def test_str(self):
        self.assertEqual(Square(1, 2, 3, 4).__str__(),
                         "[Square] (4) 2/3 - 1")

    def test_to_dictionary(self):
        self.assertEqual(Square(1, 2, 3, 4).to_dictionary(),
                         {'id': 4, 'size': 1, 'x': 2, 'y': 3})

    def test_update_args(self):
        s = Square(5, 5, 5, 5)
        s.update()
        self.assertEqual(s.id, 5)
        s.update(89)
        self.assertEqual(s.id, 89)
        s.update(89, 1)
        self.assertEqual(s.size, 1)
        s.update(89, 1, 2)
        self.assertEqual(s.x, 2)
        s.update(89, 1, 2, 3)
        self.assertEqual(str(s), "[Square] (89) 2/3 - 1")

    def test_update_kwargs(self):
        s = Square(5, 5, 5, 5)
        # update(**{ 'id': 89 })
        s.update(**{'id': 89})
        self.assertEqual(s.id, 89)
        # update(**{ 'id': 89, 'size': 1 })
        s.update(**{'id': 89, 'size': 1})
        self.assertEqual(s.size, 1)
        # update(**{ 'id': 89, 'size': 1, 'x': 2 })
        s.update(**{'id': 89, 'size': 1, 'x': 2})
        self.assertEqual(s.x, 2)
        # update(**{ 'id': 89, 'size': 1, 'x': 2, 'y': 3 })
        s.update(**{'id': 89, 'size': 1, 'x': 2, 'y': 3})
        self.assertEqual(str(s), "[Square] (89) 2/3 - 1")

    def test_create(self):
        # Square.create(**{ 'id': 89 })
        self.assertEqual(Square.create(**{'id': 89}).id, 89)
        # Square.create(**{ 'id': 89, 'size': 1 })
        self.assertEqual(Square.create(**{'id': 89, 'size': 1}).size, 1)
        # Square.create(**{ 'id': 89, 'size': 1, 'x': 2 })
        self.assertEqual(Square.create(**{'id': 89, 'size': 1, 'x': 2}).x, 2)
        # Square.create(**{ 'id': 89, 'size': 1, 'x': 2, 'y': 3 })
        s = Square.create(**{'id': 89, 'size': 1, 'x': 2, 'y': 3})
        self.assertEqual(str(s), "[Square] (89) 2/3 - 1")

    def test_save_to_file_none(self):
        Square.save_to_file(None)
        with open("Square.json", "r") as f:
            self.assertEqual(f.read(), "[]")

    def test_save_to_file_empty(self):
        Square.save_to_file([])
        with open("Square.json", "r") as f:
            self.assertEqual(f.read(), "[]")

    def test_save_to_file_one(self):
        Square.save_to_file([Square(1)])
        with open("Square.json", "r") as f:
            self.assertEqual(Square.from_json_string(f.read()),
                             [{'id': 1, 'size': 1, 'x': 0, 'y': 0}])

    def test_load_from_file_when_file_doesnt_exist(self):
        self.assertEqual(Square.load_from_file(), [])

    def test_load_from_file_when_file_exists(self):
        Square.save_to_file([Square(1)])
        self.assertEqual(str(Square.load_from_file()[0]),
                         "[Square] (1) 0/0 - 1")


if __name__ == "__main__":
    unittest.main()
