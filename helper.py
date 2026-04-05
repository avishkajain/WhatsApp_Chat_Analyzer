from urlextract import URLExtract
from wordcloud import WordCloud
import pandas as pd
from collections import Counter
import emoji
extract=URLExtract()
def fetch_stats(selected_user,df):
    if selected_user!="overall":
        df=df[df["user"]==selected_user]
        #fetch no. of messages
    num_messages=df.shape[0]
        #no of words
    words=[]
    for message in df["message"]:
            words.extend(message.split())
        #fetch number of media
    num_media_msg=df[df["message"]=="<Media omitted>\n"].shape[0]
    #fetch links
    links=[]
    for message in df["message"]:
        links.extend(extract.find_urls("message"))
    return num_messages,len(words),num_media_msg,len(links)
def create_wordcloud(selected_user,df):

    f = open("stop_hinglish.txt", "r")
    stop_words = f.read().split()
    if selected_user != "overall":
        df = df[df["user"] == selected_user]
    t = df[df["user"] != "group_notification"]
    t = t[t["message"] != "<Media omitted>\n"]
    def remove_stop_words(message):
        y=[]
        for word in message.lower().split():
            if word not in stop_words:
                y.append(word)
        return "".join(y)
    wc=WordCloud(width=500,height=500,min_font_size=10,background_color="black")
    t["message"]=t["message"].apply(remove_stop_words)
    df_wc=wc.generate(t["message"].str.cat(sep=""))
    return df_wc

 #emoji analysis
def emoji_helper(selected_user,df):
    if selected_user!="overall":
        df=df[df["user"]==selected_user]
    emojis=[]
    for message in df["message"]:
        emojis.extend([c for c in message if c in emoji.EMOJI_DATA])
    emoji_df=pd.DataFrame(Counter(emojis).most_common(20))
    return emoji_df
def most_common_words(selected_user,df):
    f=open("stop_hinglish.txt","r")
    stop_words=f.read().split()
    if selected_user!="overall":
        df=df[df["user"]==selected_user]
    t=df[df["user"]!="group_notification"]
    t=t[t["message"]!="<Media omitted>\n"]
    words=[]
    for message in t["message"]:
        for word in message.lower().split():
          if word not in stop_words:
            words.append(word)
    return_df=pd.DataFrame(Counter(words).most_common(20))
    return return_df
def monthly_timeline(selected_user,df):
    if selected_user != "overall":
        df = df[df["user"] == selected_user]
    timeline=df.groupby(["year","month_num","month"]).count()["message"].reset_index()
    time=[]
    for i in range(timeline.shape[0]):
        time.append(timeline["month"][i] + "-"+str(timeline["year"][i]))
    timeline["time"]=time
    return timeline
def daily_timeline(selected_user,df):

   if selected_user != "overall":
        df = df[df["user"] == selected_user]
   day_timeline=df.groupby("only_date").count()["message"].reset_index()


   return day_timeline
def week_activity(selected_user,df):
    if selected_user != "overall":
        df = df[df["user"] == selected_user]


    return df["day_name"].value_counts()
def month_activity(selected_user,df):
    if selected_user != "overall":
        df = df[df["user"] == selected_user]


    return df["month"].value_counts()
def activity_heatmap(selected_user,df):
    if selected_user != "overall":
        df = df[df["user"] == selected_user]
    activity=df.pivot_table(index="day_name",columns="period",values="message",aggfunc="count").fillna(0)
    return activity