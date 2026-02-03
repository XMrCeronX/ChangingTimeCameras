from logging import INFO


class Config:
    web_driver_wait = 2
    # Example "https://example.com"
    start_url = fr"C:\Users\MrCeron\Projects\ChangingTimeCameras\DATA\1 page.html"
    page_5 = fr"C:\Users\MrCeron\Projects\ChangingTimeCameras\DATA\5 page.html"
    page_6 = fr"C:\Users\MrCeron\Projects\ChangingTimeCameras\DATA\6 page.html"
    standard_password = fr'123456'

    # logging
    # !!! не забыть init_logging() !!!
    LOG_FILE_NAME = 'log.log'
    LEVEL = INFO
    LOG_ENCODING = 'UTF-8'
