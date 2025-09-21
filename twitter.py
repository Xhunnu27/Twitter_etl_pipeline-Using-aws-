import tweepy
import pandas as pd 
import json
from datetime import datetime
import s3fs

def run_twitter_etl():
access_key = "869MFBNeSVYzat8GfFgPyQQuK"
access_secret = "0aq0ncGCvmjXiewutxipq0hg9vzIfNXCH3dtDjeG7uws0EWuE3"
consumer_key = "1968248902215417856-tGlRqtfTscqmB2gS6gCZcNBoNVvskO"
consumer_secret = "vUX6sEoQC4lPM0lw6o58Vzf13bZj9uStYJkwmHkuN1mkv"

#twitter authentication
auth = tweepy.OAuthHandler(access_key,access_secret)
auth.set_access_token(consumer_key,consumer_secret)
#create an api object
api = tweepy.API(auth)

tweets = api.user_timeline(screen_name='@elonmusk',
                           count=200,
                           include_rts=False,
                           tweet_mode='extended'
                           )
#create a proper data frame for the data to be stored and then to be stored in a s3 bucket 
tweet_list =[]
for tweet in tweets:
    text = tweet._json["full_text"]

    refined_tweet = {"user": tweet.user.screen_name,
                     'text': text,
                     'favorite_count': tweet.favorite_count,
                     'retweet_count': tweet.created.at}
    tweet.list.append(refined_tweet) 

df = pd.df(tweet_list)
df.to_csv("twitter_data.csv")
