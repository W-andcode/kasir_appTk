from database.db import database
from database.produk_repo import produkRepo
from GUI.window_view import mainWindow
from logic.kasir import Kasir
from database.config import DB_NAME

def main():
    db = database(DB_NAME)
    repo = produkRepo(db)
    kasir = Kasir(repo)

    app = mainWindow(repo, kasir)
    app.run()


if __name__ == "__main__":
    main()