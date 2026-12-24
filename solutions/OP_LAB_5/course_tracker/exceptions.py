class CourseTrackerError(Exception):
    """Base exception for CourseTracker."""
    pass


class ValidationError(CourseTrackerError):
    """Raised when input data is invalid."""
    pass


class NotFoundError(CourseTrackerError):
    """Raised when an object cannot be found."""
    pass


class DuplicateError(CourseTrackerError):
    """Raised when an object already exists."""
    pass

class StorageError(CourseTrackerError):
    """Raised when a storage operation fails."""
    pass