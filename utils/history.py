class CalculationHistory:
    def __init__(self, max_history=100):
        self.history = []
        self.max_history = max_history

    def add_calculation(self, expression, result):
        """Add a calculation to history"""
        entry = {
            'expression': expression,
            'result': result,
            'timestamp': self._get_timestamp()
        }
        self.history.append(entry)

        # Keep only the last max_history entries
        if len(self.history) > self.max_history:
            self.history.pop(0)

    def get_history(self):
        """Get all history entries"""
        return self.history.copy()

    def clear_history(self):
        """Clear all history"""
        self.history.clear()

    def get_last_result(self):
        """Get the last calculation result"""
        if self.history:
            return self.history[-1]['result']
        return None

    def _get_timestamp(self):
        """Get current timestamp"""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def save_to_file(self, filename):
        """Save history to file"""
        import json
        try:
            with open(filename, 'w') as f:
                json.dump(self.history, f, indent=2)
        except Exception as e:
            print(f"Error saving history: {e}")

    def load_from_file(self, filename):
        """Load history from file"""
        import json
        try:
            with open(filename, 'r') as f:
                self.history = json.load(f)
        except FileNotFoundError:
            pass  # File doesn't exist, start with empty history
        except Exception as e:
            print(f"Error loading history: {e}")