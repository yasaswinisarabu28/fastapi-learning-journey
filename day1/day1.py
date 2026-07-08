from fastapi import FastAPI
app=FastAPI()
@app.get("/students/{id}")
def getvalue(id:int):

    if id==1:
        return{
            "id":1,
            "name":"ashu"
        }
    elif id==2:
        return{
            
            "id":2,
            "name":"yashu"
        
        }
    else:
        return{
            "message":"student not found"
        }

@app.get("/faculty")
def faculty():
    return["dhanaraju sir"]