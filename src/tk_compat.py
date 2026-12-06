"""Lightweight tkinter stand-in for builds whose Python has no Tcl/Tk.

This project's GUI is rendered by pywebview; tkinter is only used for:
  * StringVar / IntVar / BooleanVar as *type markers* in script.CONFIG_VAR_LIST
    and the matching ``is`` checks in gui.py
  * an update-progress class in auto_updater.py that is never instantiated

Those use cases need no real Tk widgets, so this module provides only the
names the code touches. Keeping it importable without Tcl/Tk lets the
PyInstaller build run on the standard pythoncore-3.10 installs, which are
shipped without tkinter.
"""


class _Var:
    """Minimal stand-in for a tkinter Variable (type marker only)."""

    def __init__(self, value=None, *args, **kwargs):
        self._value = value

    def get(self):
        return self._value

    def set(self, value):
        self._value = value


class StringVar(_Var):
    pass


class IntVar(_Var):
    pass


class BooleanVar(_Var):
    pass


class Toplevel:
    """Placeholder base class; update progress window is never created."""

    def __init__(self, *args, **kwargs):
        pass


class _Ttk:
    Progressbar = Toplevel
    Label = Toplevel


ttk = _Ttk()

Tk = Toplevel
