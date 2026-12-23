import sqlite3
class Finance:
    def __init__(self,path=":memory:"):
        self.db=sqlite3.connect(path);self.db.execute("CREATE TABLE IF NOT EXISTS tx(id INTEGER PRIMARY KEY,day TEXT,category TEXT,amount REAL,kind TEXT)")
    def add(self,day,category,amount,kind="expense"):
        if amount<=0: raise ValueError("amount must be positive")
        cur=self.db.execute("INSERT INTO tx(day,category,amount,kind) VALUES(?,?,?,?)",(day,category,amount,kind));self.db.commit();return cur.lastrowid
    def delete(self,i): self.db.execute("DELETE FROM tx WHERE id=?",(i,));self.db.commit()
    def list(self): return [dict(zip(["id","day","category","amount","kind"],r)) for r in self.db.execute("SELECT * FROM tx ORDER BY day")]
    def category_totals(self):
        return {c:round(v,2) for c,v in self.db.execute("SELECT category,SUM(amount) FROM tx WHERE kind='expense' GROUP BY category")}
    def monthly_chart(self):
        return [{"month":m,"expenses":round(v,2)} for m,v in self.db.execute("SELECT substr(day,1,7),SUM(amount) FROM tx WHERE kind='expense' GROUP BY 1 ORDER BY 1")]
    def budget_progress(self,category,budget):
        spent=self.category_totals().get(category,0)
        return {"category":category,"spent":spent,"budget":budget,"percent":round(spent/budget*100,1) if budget else 0}
    def balance(self):
        inc=self.db.execute("SELECT COALESCE(SUM(amount),0) FROM tx WHERE kind='income'").fetchone()[0]
        exp=self.db.execute("SELECT COALESCE(SUM(amount),0) FROM tx WHERE kind='expense'").fetchone()[0]
        return round(inc-exp,2)
