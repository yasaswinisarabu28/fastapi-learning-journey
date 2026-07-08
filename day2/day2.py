from fastapi import FastAPI
app=FastAPI()
@app.get("/students/")
def getvalue(branch:str,exp:int):
    return {{
        "branch":branch,
        "exp":20},
        {
        "branch":branch,
        "exp":20
        },
        {
        "branch":branch,
        "exp":20
        }
    }
@app.get("/faculty")
def faculty():
    return["dhanaraju sir"]