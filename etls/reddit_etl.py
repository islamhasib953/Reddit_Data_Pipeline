import sys
import numpy as np
import pandas as pd
import praw
from praw import Reddit
import logging
import os

from utils.constants import POST_FIELDS

logger = logging.getLogger(__name__)


def connect_reddit(client_id, client_secret, user_agent) -> Reddit:
    try:
        reddit = praw.Reddit(client_id=client_id,
                             client_secret=client_secret,
                             user_agent=user_agent)
        logger.info("Connected to Reddit!")
        return reddit
    except Exception as e:
        logger.error(f"Failed to connect to Reddit: {str(e)}")
        sys.exit(1)


def extract_posts(reddit_instance: Reddit, subreddit: str, time_filter: str, limit=None):
    logger.info(f"Extracting posts from r/{subreddit}...")
    subreddit = reddit_instance.subreddit(subreddit)
    posts = subreddit.top(time_filter=time_filter, limit=limit)

    post_lists = []

    for post in posts:
        post_dict = vars(post)
        post_data = {key: post_dict[key] if key != 'author' else str(
            post_dict[key]) for key in POST_FIELDS}
        post_lists.append(post_data)

    logger.info(f"Extracted {len(post_lists)} posts from r/{subreddit}")
    logger.info(
        f"Sample post: {post_lists[0] if post_lists else 'No posts found'}")
    return post_lists


def transform_data(post_df: pd.DataFrame):
    logger.info("Transforming data...")
    post_df['created_utc'] = pd.to_datetime(post_df['created_utc'], unit='s')
    post_df['over_18'] = np.where((post_df['over_18'] == True), True, False)
    post_df['author'] = post_df['author'].astype(str)
    edited_mode = post_df['edited'].mode()
    post_df['edited'] = np.where(post_df['edited'].isin(
        [True, False]), post_df['edited'], edited_mode).astype(bool)
    post_df['num_comments'] = post_df['num_comments'].astype(int)
    post_df['score'] = post_df['score'].astype(int)
    post_df['title'] = post_df['title'].astype(str)
    logger.info("Transformation complete.")
    return post_df


def load_data_to_csv(data: pd.DataFrame, path: str):
    logger = logging.getLogger(__name__)
    logger.info(f"Attempting to save CSV to {path}")
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        data.to_csv(path, index=False)
        logger.info(f"CSV saved successfully to {path}")
    except Exception as e:
        logger.error(f"Failed to save CSV to {path}: {str(e)}")
        raise
