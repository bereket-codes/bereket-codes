from pathlib import Path

p = Path("README.md")
s = p.read_text(encoding="utf-8")

OLD_BULLET = "Node.js, Express, Supabase (Postgres, auth, storage, row-level security), SQL, REST APIs"
NEW_BULLET = "PHP, MySQL (schema design, PDO), Supabase (Postgres, auth, storage, row-level security), SQL, REST APIs"
assert s.count(OLD_BULLET) == 1, "backend bullet"
s = s.replace(OLD_BULLET, NEW_BULLET, 1)

OLD_BADGES = (
    "![Node.js](https://img.shields.io/badge/Node.js-5FA04E?style=flat-square&logo=nodedotjs&logoColor=white)\n"
    "![Express](https://img.shields.io/badge/Express-000000?style=flat-square&logo=express&logoColor=white)"
)
NEW_BADGES = (
    "![PHP](https://img.shields.io/badge/PHP-777BB4?style=flat-square&logo=php&logoColor=white)\n"
    "![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white)"
)
assert s.count(OLD_BADGES) == 1, "node/express badges"
s = s.replace(OLD_BADGES, NEW_BADGES, 1)

p.write_text(s, encoding="utf-8")
print("patched", len(s))
