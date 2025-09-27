from persistencia.database import init_db
from vistas.dashboard import Dashboard

if __name__ == "__main__":
    init_db()
    app = Dashboard()
    app.mainloop()
