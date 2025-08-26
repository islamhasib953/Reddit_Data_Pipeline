import pandas as pd
import logging
from etls.reddit_etl import connect_reddit, extract_posts, load_data_to_csv, transform_data
from utils.constants import CLIENT_ID, OUTPUT_PATH, SECRET

logger = logging.getLogger(__name__)


def reddit_pipeline(file_name: str, subreddit: str, time_filter='day', limit=None):
    logger.info("Starting reddit_pipeline")

    # Connection
    logger.info("Connecting to Reddit...")
    instance = connect_reddit(CLIENT_ID, SECRET, 'Airscholar Agent')

    # Extraction
    logger.info(f"Extracting posts from r/{subreddit}...")
    posts = extract_posts(instance, subreddit, time_filter, limit)
    logger.info(f"Extraction complete. Got {len(posts)} posts.")

    # Transformation
    logger.info("Transforming data...")
    post_df = pd.DataFrame(posts)
    post_df = transform_data(post_df)
    logger.info(f"Transformation complete. DataFrame shape: {post_df.shape}")

    # Load to CSV
    logger.info(f"Saving data to CSV at {OUTPUT_PATH}/{file_name}.csv...")
    file_path = f'{OUTPUT_PATH}/{file_name}.csv'
    load_data_to_csv(post_df, file_path)
    logger.info(f"Data saved to {file_path}")

    return file_path
