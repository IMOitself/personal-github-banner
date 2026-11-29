from get_data import GetData
from edit_banner import EditBanner

banner_main = "banner-main.svg"
banner_recent_repo = "banner-recent-repo.svg"
redirect_to_recent_repo = "redirect-to-recent-repo.html"

GetData = GetData()
overall_commits = GetData.get_overall_commits()
days_streak, isStreakPaused = GetData.get_days_streak()
recent_repo = GetData.get_recently_edited_repo_by_user()

EditBanner.check_special_date(banner_main)
EditBanner.change_date_to_today(banner_main)
EditBanner.change_overall_commits(banner_main, overall_commits)
EditBanner.change_days_streak(banner_main, days_streak, isStreakPaused)
EditBanner.change_repo_name(banner_recent_repo, recent_repo['nameWithOwner'])
EditBanner.change_repo_description(banner_recent_repo, recent_repo['description'])
EditBanner.change_repo_language(banner_recent_repo, recent_repo['primaryLanguage'])
EditBanner.change_repo_is_archive(banner_recent_repo, recent_repo['isArchived'])
EditBanner.change_repo_last_update_date(banner_recent_repo, recent_repo['lastUpdateDate'])
EditBanner.change_repo_commit_count(banner_recent_repo, recent_repo['commitCount'])
EditBanner.toggle_repo_is_private_icon(banner_recent_repo, recent_repo['isPrivate'])
EditBanner.change_sparkline_graph(banner_recent_repo, recent_repo['commitAdditionsAndDeletions'])
EditBanner.change_redirect_to_recent_repo_url(redirect_to_recent_repo, recent_repo['url'])
