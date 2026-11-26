# Конфигурация приложения — все настройки в одном месте
# Меняй здесь не трогая основной код

# настройки сервера
HOST = "127.0.0.1"
PORT = 5000
DEBUG = True

# настройки хранения
BOARD_FILE = "board.json"
BACKUP_DIR = "backups"
EXPORT_DIR = "exports"
MAX_BACKUPS = 10

# настройки карточек
MAX_TITLE_LENGTH = 100
MAX_DESC_LENGTH = 500
VALID_PRIORITIES = ("low", "normal", "high")
DEFAULT_PRIORITY = "normal"

# настройки уведомлений
SROCHNYE_DNEY = 1      # показываем если висит больше N дней
ZAVISSHIE_DNEY = 5     # считаем зависшей если старше N дней

# настройки истории
HISTORY_FILE = "history.json"
MAX_HISTORY = 100      # максимум записей в истории