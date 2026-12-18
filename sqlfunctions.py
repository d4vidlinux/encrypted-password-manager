import sqlite3
import string
import secrets
from cryptography.fernet import Fernet
from pathlib import Path

path = Path("decrypt.key")

if path.exists():
    key = path.read_bytes()
else:
    key = Fernet.generate_key()
    path.write_bytes(key)


f = Fernet(key)





def encryptSrc(user_id):
    with sqlite3.connect("passwordManager.db") as conn:
        cursor = conn.cursor()

        items = cursor.execute("SELECT id, password FROM password_manager")
        for_encrypt = items.fetchall()

        for id, password in for_encrypt:
            token_encrypted = f.encrypt(password.encode()).decode()
            cursor.execute("UPDATE password_manager SET password = ? WHERE id = ? AND user_id = ?", (token_encrypted, id, user_id))


        conn.commit()


        
def decryptSrc(user_id):

    with sqlite3.connect("passwordManager.db") as conn:
        cursor = conn.cursor()

        items = cursor.execute("SELECT id, password FROM password_manager")
        for_decrypt = items.fetchall()

        for id, password in for_decrypt:
            token_encrypted = f.decrypt(password.encode()).decode()
            cursor.execute("UPDATE password_manager SET password = ? WHERE id = ? AND user_id = ?", (token_encrypted, id, user_id))
        
        conn.commit()




def generatePassword():
    allString = string.ascii_letters + string.digits + "!@#$%*()"
    passwordList = [secrets.choice(allString) for i in range(10)]
    return "".join(passwordList)


def createTable():
    with sqlite3.connect("passwordManager.db") as conn:
        cursor = conn.cursor()

        cursor.execute("CREATE TABLE IF NOT EXISTS user_registers (id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT, user TEXT NOT NULL UNIQUE, password TEXT NOT NULL)")

        cursor.execute("CREATE TABLE IF NOT EXISTS password_manager (id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT, user_id INTEGER NOT NULL UNIQUE, platform TEXT NOT NULL, user TEXT NOT NULL, password TEXT NOT NULL, FOREIGN KEY (user_id) REFERENCES user_registers(id) ON DELETE CASCADE)")

        conn.commit()


def registerUser(user, password):
    with sqlite3.connect("passwordManager.db") as conn:
        cursor = conn.cursor()

        try:
            cursor.execute("INSERT INTO user_registers (user, password) VALUES (?, ?)", (user, password))
            conn.commit()
            return True, "User created successfully!"
        except sqlite3.IntegrityError:
            return False, "User already exists!"



def loginUser(user, password):
    with sqlite3.connect("passwordManager.db") as conn:
        cursor = conn.cursor()

    cursor.execute("SELECT id, password FROM user_registers WHERE user = ?", (user, ))
    result = cursor.fetchone()

    if result is None:
        return False, "User or password is incorrect!"
    
    elif result[1] != password:
        return False, "User or password is incorrect!"

    return True, "Login Successful!", result[0]


        


def deleteUser(user, password):
    with sqlite3.connect("passwordManager.db") as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT password FROM user_registers WHERE user = ?", (user, ))
        result = cursor.fetchone()
    
        if result is None:
            return False, "User or password is incorrect!"
        
        elif result[0] != password:
            return False, "User or password is incorrect!"


        cursor.execute("DELETE FROM user_registers WHERE user = ? AND password = ?", (user, password))

        conn.commit()
        return True, "Account deleted!"
        


def createAccount(id, platform, user, password):
    with sqlite3.connect("passwordManager.db") as conn:
        cursor = conn.cursor()

        if not password:
            cursor.execute("INSERT INTO password_manager (user_id, platform, user, password) VALUES (?, ?, ?, ?)", (id, platform, user, generatePassword()))
        else:
            cursor.execute("INSERT INTO password_manager (user_id, platform, user, password) VALUES (?, ?, ?, ?)",(id, platform, user, password))

        conn.commit()


def changePassword(id, platform, user, password):
    with sqlite3.connect("passwordManager.db") as conn:
        cursor = conn.cursor()

        if not password:
            cursor.execute("UPDATE password_manager SET password = ? WHERE platform = ? AND user = ? AND user_id = ?", (generatePassword(), platform, user, id))
        else:
            cursor.execute("UPDATE password_manager SET password = ? WHERE platform = ? AND user = ? AND user_id = ?", (password, platform, user, id))

        conn.commit()


def deleteAccount(id, platform, user, password):
    with sqlite3.connect("passwordManager.db") as conn:
        cursor = conn.cursor()

        cursor.execute("DELETE FROM password_manager WHERE platform = ? AND user = ? AND password = ? AND user_id = ?", (platform, user, password, id))

        conn.commit()


def readTable(id):
    with sqlite3.connect("passwordManager.db") as conn:
        cursor = conn.cursor()

        items = cursor.execute("SELECT id, platform, user, password FROM password_manager WHERE user_id = ?", (id,))
        return items.fetchall()
    
    


        

        
