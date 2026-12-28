import logging

logger = logging.getLogger("unityagents")


class UnityException(Exception):
    """
    Any error related to ml-agents environment.
    """


class UnityEnvironmentException(UnityException):
    """
    Related to errors starting and closing environment.
    """


class UnityActionException(UnityException):
    """
    Related to errors with sending actions.
    """


class UnityTimeOutException(UnityException):
    """
    Related to errors with communication timeouts.
    """

    def __init__(self, message, log_file_path=None):
        if log_file_path is not None:
            try:
                with open(log_file_path, "r") as f:
                    printing = False
                    unity_error = "\n"
                    for l in f:
                        l = l.strip()
                        if (l == "Exception") or (l == "Error"):
                            printing = True
                            unity_error += "----------------------\n"
                        if l == "":
                            printing = False
                        if printing:
                            unity_error += l + "\n"
                    logger.info(unity_error)
                    logger.error(
                        "An error might have occured in the environment. "
                        f"You can check the logfile for more information at {log_file_path}"
                    )
            except (OSError, UnicodeError):
                logger.error(
                    "An error might have occured in the environment. "
                    "No unity-environment.log file could be found."
                )
        super().__init__(message)
