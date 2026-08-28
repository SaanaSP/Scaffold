from .tlf import game

class _suppression:
    @staticmethod
    def __enter__():
        game._suppressing = True

    @staticmethod
    def __exit__(exc_type, exc_val, exc_tb):
        game._suppressing = False

suppression = _suppression()