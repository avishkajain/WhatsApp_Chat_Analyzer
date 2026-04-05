import streamlit as st
import preprocessor
import helper
import matplotlib.pyplot as plt
import seaborn as sns
st.sidebar.title("whatsapp chat analyzer")
uploaded_file = st.sidebar.file_uploader("Choose a file")
if uploaded_file is not None:
    # To read file as bytes:
   bytes_data = uploaded_file.getvalue()
   data=bytes_data.decode("utf-8")#write waliline hatao
   df=preprocessor.preprocess(data)

   #fetch unique users
   user_list=df["user"].unique().tolist()
   user_list.remove("group_notification")
   user_list.sort()
   user_list.insert (0,"overall")
   selected_user=st.sidebar.selectbox("show analysis wrt",user_list)
   if st.sidebar.button("SHOW ANALYSIS") :
      num_messages,words,num_media_msg,num_links=helper.fetch_stats(selected_user,df)
      st.title("Chat Statistics")
      col1,col2,col3,col4=st.columns(4)
      with col1:
         st.header("total messages")
         st.title(num_messages)
      with col2:
         st.header("total  words")
         st.title(words)
      with col3:
         st.header("total media shared")
         st.title(num_media_msg)
      with col4:
         st.header("total links shared")
         st.title(num_links)
#timeline
      st.title("MONTHLY TIMELINE")
      timeline=helper.monthly_timeline(selected_user,df)
      fig,ax=plt.subplots()
      ax.plot(timeline["time"],timeline["message"])
      plt.xticks(rotation="vertical")
      st.pyplot(fig)
      #daily timeline
      st.title("daily TIMELINE")
      day_timeline = helper.daily_timeline(selected_user,df)
      fig,ax = plt.subplots()
      ax.plot(day_timeline["only_date"], day_timeline["message"])
      plt.xticks(rotation="vertical")
      st.pyplot(fig)

      #activity
      st.title(" ACTIVITY MAP")
      col1,col2=st.columns(2)
      with col1:
         st.header("MOST BUSY DAY")
         busy_day=helper.week_activity(selected_user,df)
         fig,ax=plt.subplots()
         ax.bar(busy_day.index,busy_day.values)
         st.pyplot(fig)
      with col2:
         st.header("MOST BUSY MONTH")
         busy_month = helper.week_activity(selected_user, df)
         fig, ax = plt.subplots()
         ax.bar(busy_month.index, busy_month.values,color="orange")
         plt.xticks(rotation="vertical")
         st.pyplot(fig)
   st.title("WEEKLY ACTIVITY MAP")
   user=helper.activity_heatmap(selected_user,df)
   fig,ax = plt.subplots()
   ax=sns.heatmap(user)
   st.pyplot(fig)


      #wordcloud
   st.title("word cloud")
   df_wc=helper.create_wordcloud(selected_user,df)
   fig,ax=plt.subplots()

   ax.imshow(df_wc)
   st.pyplot(fig)


         #most common words
   most_common=helper.most_common_words(selected_user, df)
   fig,ax=plt.subplots()
   ax.barh(most_common[0],most_common[1])
   plt.xticks(rotation="vertical")
   st.title("most common words")
   st.pyplot(fig)
    #
   st.dataframe(most_common)
   emoji_df=helper.emoji_helper(selected_user,df)

   st.title("emoji analysis")
   col1,col2=st.columns(2)
   with col1:
       st.dataframe(emoji_df)
   with col2:
     fig,ax=plt.subplots()
     ax.pie( emoji_df[1],labels=emoji_df[0],autopct="%0.2f")
     st.pyplot(fig)
