import os
import sys
from unittest.mock import patch
import pytest

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from project import add_note,edit_note,todo_list

def test_add_note(tmp_path):
    test_file=tmp_path/"test_note.txt"

    with patch('builtins.input',side_effect=["Test content","test_note"]):
        add_note(file_path=str(test_file))

    assert test_file.exists()
    assert "Test content" in test_file.read_text()

def test_edit_note(tmp_path):
    test_file=tmp_path/"test_edit.txt"
    test_file.write_text("old content")

    with patch('builtins.input',side_effect=["1","New content"]):
        edit_note(file_path=str(test_file))

    content=test_file.read_text()
    assert "old content" in content

def test_todo_list(tmp_path):
    test_file=tmp_path/"test_todo.txt"

    with patch('builtins.input',side_effect=["Task 1","done","test_todo"]):
        todo_list(file_path=str(test_file))

    assert "Task 1" in test_file.read_text()
