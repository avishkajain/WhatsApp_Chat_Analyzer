import re
import pandas as pd

def preprocess(data):
    pattern = "\d{1,2}/\d{2}/\d{2,4},\s\d{2}:\d{2}\s-\s"  # very imp to use \s for spaces
    messages = re.split(pattern, data)[1:]  # after 1 all the data because 0 was empty its a list,re.split pattern will go and alsore.split convert string to list
    dates = re.findall(pattern, data)
    df = pd.DataFrame({"user_message": messages, "message date": dates})

    # convert message date to date time
    df["message date"] = pd.to_datetime(df["message date"],format="%d/%m/%y, %H:%M - ")
                                          # spaces matters a lot in format
    users = []
    messages = []
    for message in df['user_message']:
        entry = re.split('([\w\W]+?):\s', message)  # "" "aashika" "hello" 0 is empty string
        if len(entry)>2:  # user name #basically mean 1 onward like kya aashika hello toh true hai ya only 0 per message encypted hai toh false
            users.append(entry[1])
            messages.append(" ".join(entry[2:]))
        else:
            users.append('group_notification')
            messages.append(entry[0])
    df['user'] = users#biggest mistake loop ke andar the baar baar update hota toh 1 hi aata
    df['message'] = messages
    df.drop(columns=['user_message'], inplace=True)
    df["year"] = df["message date"].dt.year
    df["month"] = df["message date"].dt.month_name()
    df["day"] = df["message date"].dt.day
    df["hour"] = df["message date"].dt.hour
    df["month_num"]=df["message date"].dt.month
    df["minutes"] = df["message date"].dt.minute
    df["only_date"]=df["message date"].dt.date
    df["day_name"]=df["message date"].dt.day_name()
    period=[]
    for hour in df[["day_name","hour"]]["hour"]:
        if hour==23:
            period.append(str(hour) +"_" + str("00"))
        elif hour==0:
            period.append(str(hour) + "_" + str(hour+1))
        else:
            period.append(str(hour) + "-" + str(hour+1))
    df["period"]=period
    return df