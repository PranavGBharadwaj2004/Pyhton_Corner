#A server has milliions of log records

def record_logs(logs):
    for log in logs:
        yield log

def extract_status(logs):
    for log in logs:
        timestamp,user_id,status=log.split(",")
        yield timestamp,user_id,int(status)

def filter_errors(records):
    for timestamp,user_id,status in records:
        if status >=400:
            yield timestamp,user_id,status

logs=["10:01,U101,200","10:02,U102,404","10:30,U103,200","10:04,U104,500","10:05,U105,403"]
data=record_logs(logs)
data=extract_status(data)
errors=filter_errors(data)
count=0

for error in errors:
    print(error)
    count+=1
print("Total Errors:",count)

#O/P
#PS C:\Users\29\.vs> & "C:\Program Files\Python314\python.exe" "c:/Users/MY.AC.P2MCA25029/.vscode/APP Lab/A server has milliions of log records.py"
#('10:02', 'U102', 404)
#('10:04', 'U104', 500)
#('10:05', 'U105', 403)
#Total Errors: 3