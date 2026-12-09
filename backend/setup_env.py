"""İlk çalıştırmada .env üretir ve SECRET_KEY'i rastgele doldurur."""
import secrets, pathlib
d = pathlib.Path(__file__).parent
env, ex = d / ".env", d / ".env.example"
if not env.exists():
    env.write_text(ex.read_text(encoding="utf-8").replace("SECRET_KEY=CHANGE_ME", f"SECRET_KEY={secrets.token_hex(32)}"), encoding="utf-8")
    print(".env oluşturuldu (SECRET_KEY rastgele).")
