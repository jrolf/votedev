"""
Core functionality for votedev.
"""


def hello() -> str:
    """Return a greeting message with the current version.
    
    Returns:
        str: A greeting message including the package version.
    """
    from . import __version__
    return f"Hello from votedev v{__version__}!"
