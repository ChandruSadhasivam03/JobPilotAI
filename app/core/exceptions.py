class JobPilotError(Exception):
    """Base exception for the application."""
    pass


class ResumeNotFoundError(JobPilotError):
    """Raised when the resume file is missing."""
    pass


class ResumeParseError(JobPilotError):
    """Raised when a resume cannot be parsed."""
    pass


class DatabaseConnectionError(JobPilotError):
    """Raised when the database cannot be reached."""
    pass