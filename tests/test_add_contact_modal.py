import unittest

from textual.app import App
from textual.widgets import Input, Static

from tor_direct.ui.modals import AddContactModal


class ModalHarness(App):
    def __init__(self):
        super().__init__()
        self.dismissals = []

    def on_mount(self):
        self.push_screen(AddContactModal(), self.dismissals.append)


class AddContactModalTests(unittest.IsolatedAsyncioTestCase):
    async def test_invalid_input_is_kept_for_editing(self):
        app = ModalHarness()
        async with app.run_test() as pilot:
            field = app.screen.query_one("#onion-input", Input)
            hint = app.screen.query_one("#hint-error", Static)
            field.value = "unfinished input"
            await pilot.pause()
            await pilot.press("enter")
            self.assertEqual(field.value, "unfinished input")
            self.assertTrue(hint.has_class("visible"))
            self.assertTrue(field.has_focus)
            field.value += "x"
            await pilot.pause()
            self.assertFalse(hint.has_class("visible"))
            await pilot.press("escape")
            await pilot.pause()
            self.assertEqual(app.dismissals, [None])

    async def test_empty_submit_still_cancels(self):
        app = ModalHarness()
        async with app.run_test() as pilot:
            await pilot.press("enter")
            await pilot.pause()
            self.assertEqual(app.dismissals, [None])
