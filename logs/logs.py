from logging import Formatter, getLogger, FileHandler, StreamHandler
from config import Config


def init_logging():
    logFormatter = Formatter("%(asctime)s [%(threadName)s] [%(levelname)-7.7s]: %(message)s.")
    rootLogger = getLogger()
    rootLogger.setLevel(Config.LEVEL)

    fileHandler = FileHandler(Config.LOG_FILE_NAME, 'a', Config.LOG_ENCODING)
    fileHandler.setFormatter(logFormatter)
    rootLogger.addHandler(fileHandler)

    consoleHandler = StreamHandler()
    consoleHandler.setFormatter(logFormatter)
    rootLogger.addHandler(consoleHandler)
