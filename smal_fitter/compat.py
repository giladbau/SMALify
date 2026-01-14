"""
Compatibility patches for Python 3.11+ and modern library versions.

This module must be imported BEFORE any imports that might load chumpy or numpy.

Patches applied:
- inspect.getargspec (removed in Python 3.11) -> inspect.getfullargspec
- numpy type aliases (removed in NumPy 2.0) -> restored for chumpy compatibility
- Suppress NumPy deprecation warnings from old pickle files
"""

# Suppress NumPy deprecation warnings from old pickle files with legacy dtype specs
import warnings
warnings.filterwarnings('ignore', message='.*dtype.*align.*', category=DeprecationWarning)
warnings.filterwarnings('ignore', message='.*dtype.*align.*', category=FutureWarning)
try:
    from numpy import VisibleDeprecationWarning
    warnings.filterwarnings('ignore', message='.*dtype.*align.*', category=VisibleDeprecationWarning)
except ImportError:
    pass

# Python 3.11+ compatibility: patch inspect.getargspec
import inspect
if not hasattr(inspect, 'getargspec'):
    inspect.getargspec = inspect.getfullargspec

# NumPy 2.0 compatibility: restore removed type aliases for chumpy
import numpy
numpy.bool = numpy.bool_
numpy.int = numpy.int_
numpy.float = numpy.float64
numpy.complex = numpy.complex128
numpy.object = numpy.object_
numpy.str = numpy.str_
numpy.unicode = numpy.str_
