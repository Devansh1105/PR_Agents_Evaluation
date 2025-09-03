from dotenv import load_dotenv
import os
from github import Github
from github import Auth
import sqlite3

load_dotenv()

auth = Auth.Token(os.getenv("PAT", ""))
g = Github(auth=auth)
repo = g.get_repo("Devansh1105/test")  # get any repo
pulls = repo.get_pulls(state='closed', sort='created') # get pulls associated with repo, this is a lazy iterator so will send qpi request as we loop

con = sqlite3.connect("Pull_req.db")
cur = con.cursor()
cols = (
    'assignee', 'assignees', 'author_association', 'base', 'body', 'changed_files',
    'comments', 'comments_url', 'commits', 'commits_url', 'complete', 'completed',
    'created_at', 'delete_branch', 'delete_labels',
    'deletions', 'diff_url',
    'etag', 'get__repr__', 'get_comment', 'get_comments', 'get_commits', 'get_files', 'get_issue_comment',
    'get_issue_comments', 'get_issue_events', 'get_issue_timeline', 'get_labels', 'get_review', 'get_review_comment',
    'get_review_comments', 'get_review_requests', 'get_reviews', 'get_single_review_comments', 'head', 'html_url', 'id',
    'is_graphql', 'is_merged', 'is_rest', 'issue_url', 'labels', 'last_modified', 'last_modified_datetime', 'locked',
    'mergeable', 'mergeable_state',
    'merged', 'merged_at', 'merged_by', 'milestone', 'node_id', 'number', 'patch_url', 'raw_data', 'raw_headers',
    'rebaseable', 'requested_reviewers', 'requested_teams', 'requester',
    'review_comment_url', 'review_comments', 'review_comments_url',
    'state', 'statuses_url', 'title', 'updated_at', 'url', 'user'
) 
# have to go through these decide what to keep and how
# we can create seperate table for reviews, comments associated with each pull req -- so will just basic database schema


cur.execute(f"CREATE TABLE PR({', '.join(cols)})")
con.close()
