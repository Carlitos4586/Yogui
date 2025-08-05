import unittest
from automation.anydesk_controller import AnyDeskController

class TestAnyDeskController(unittest.TestCase):

    def test_singleton(self):
        instance1 = AnyDeskController.get_instance()
        instance2 = AnyDeskController.get_instance()
        self.assertIs(instance1, instance2)

if __name__ == "__main__":
    unittest.main()
