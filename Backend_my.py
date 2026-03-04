import sqlite3

con = sqlite3.connect("my.db")
cur = con.cursor()
def post():
    cur.execute(
    "CREATE TABLE IF NOT EXISTS goals(player, team, no_of_goals)")
    player = input("What is the name of your player")
    team = input("What team does he play for")
    no_goals = int(input("How many goals has he scored?"))
    cur.execute("INSERT INTO goals(player,team,no_of_goals) VALUES(?,?,?)",(player,team,no_goals)
    )
    con.commit()
    pass
def get():
    decision = input("What do you want to get all data or a specific player: type all if all and player if a specific player.?/ ? ")
    if decision == "all":
        cur.execute("SELECT * FROM goals ")
        datas = cur.fetchall()
    elif decision == "player":
        player = input("what is the name of your ")
        cur.execute("SELECT * FROM goals WHERE player = ?",(player,))
        datas = cur.fetchall()
    else:
        print("invalid input")
        return

    print("player | team | no_goals")
    print("-"*25)

    for data in datas:
        print(f"{data[0]:<20},{data[1]:<20},{data[2]:<20}")
def delete():
    decision = input("enter the player you wish to delete.")
    cur.execute("DELETE FROM goals WHERE player = ?",(decision,))
    con.commit()






while 1>0 :
    decision = input("what would you like to do with the db")
    if decision == "post":
        post()
    elif decision == "get":
        get()
    elif decision == "delete":
        delete()
    else:
        print("Invalid operation")
con.close()





