import unittest
class logger:
    instance=None
    @staticmethod
    def get_instance():
        if logger.instance is None:
            logger.instance = logger()
        return logger.instance
    def __init__(self):
        self.logs = []
    def log(self, message):
        self.logs.append(message)
    def get_logs(self):
        return self.logs
class TestLogger(unittest.TestCase):
    def setUp(self):
        self.logger = logger.get_instance()
        self.logger.logs = []  
    def test_singleton_instance(self):
        logger1 = logger.get_instance()
        logger2 = logger.get_instance()
        self.assertIs(logger1, logger2) #output: True
    def test_log_message(self):
        self.logger.log("Test message")
        self.assertIn("Test message", self.logger.get_logs())
    def test_multiple_logs(self):
        messages = ["First log", "Second log", "Third log"]
        for msg in messages:
            self.logger.log(msg)
        self.assertEqual(self.logger.get_logs(), messages)
        
if __name__ == '__main__':
    unittest.main()   
