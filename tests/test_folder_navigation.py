import os
import tempfile
import unittest

import rclone_gui


class FakeListbox:
    def __init__(self, items, selected_index=0):
        self.items = items
        self.selected_index = selected_index

    def curselection(self):
        return (self.selected_index,)

    def get(self, index):
        return self.items[index]


class FakeVar:
    def __init__(self, value=""):
        self.value = value

    def get(self):
        return self.value

    def set(self, value):
        self.value = value


class FolderNavigationTests(unittest.TestCase):
    def make_gui(self):
        gui = object.__new__(rclone_gui.RcloneGUI)
        gui.master = None
        gui.logged_messages = []
        gui.log_message_gui = lambda message, **kwargs: gui.logged_messages.append((message, kwargs))
        return gui

    def test_local_double_click_enters_selected_folder(self):
        with tempfile.TemporaryDirectory() as current_dir:
            child_dir = os.path.join(current_dir, "child")
            os.mkdir(child_dir)

            gui = self.make_gui()
            gui.local_files_list = FakeListbox(["child/"])
            gui.current_local_path = FakeVar(current_dir)
            gui.refresh_local_files_called = False
            gui.refresh_local_files = lambda: setattr(gui, "refresh_local_files_called", True)

            gui.on_local_double_click(None)

            self.assertEqual(gui.current_local_path.get(), child_dir)
            self.assertTrue(gui.refresh_local_files_called)

    def test_remote_double_click_enters_selected_folder(self):
        gui = self.make_gui()
        gui.remote_files_list = FakeListbox(["child/"])
        gui.remote_nav_target = None
        gui.refresh_remote_files = lambda sub_item_nav=None: setattr(gui, "remote_nav_target", sub_item_nav)

        gui.on_remote_double_click(None)

        self.assertEqual(gui.remote_nav_target, "child/")


if __name__ == "__main__":
    unittest.main()
