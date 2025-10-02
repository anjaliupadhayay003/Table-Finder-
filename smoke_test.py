import requests

s = requests.Session()
BASE = "http://127.0.0.1:8000"

# 1. Check home
r = s.get(BASE + "/")
assert r.status_code == 200, "Home not 200"

# 2. Login (manager)
login_page = s.get(BASE + "/accounts/login/")
login_data = {"username":"manager","password":"manager123","next":"/dashboard/"}
r = s.post(BASE + "/accounts/login/", data=login_data)
assert r.status_code in (200,302), "Login failed"

# 3. Dashboard
r = s.get(BASE + "/dashboard/")
assert r.status_code == 200, "Dashboard not accessible after login"

print("Smoke tests passed")
