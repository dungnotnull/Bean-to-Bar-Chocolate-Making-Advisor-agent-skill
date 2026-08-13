"""hooks package — re-exports HOOKS and the individual hook functions."""
from .hooks import HOOKS, pre_dispatch, context_window_manager, post_response, on_error

__all__ = ["HOOKS", "pre_dispatch", "context_window_manager", "post_response", "on_error"]