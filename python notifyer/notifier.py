import time
import os
from winotify import Notification
from topnews import topStories

def notify_me():
    # path to icon image
    ICON_PATH = os.path.abspath("news_icon.ico")

    # fetch news items
    newsitems = topStories()

    if not newsitems:
        print("No news items found.")
        return

    for newsitem in newsitems[:5]: # Show top 5 news items
        title = newsitem.get('title', 'News Update')
        message = newsitem.get('description', 'Check the latest headlines.')
        
        # Ensure title and message are strings and not too long
        title = str(title)[:64]
        message = str(message)[:256]

        print(f"Showing notification: {title}")
        
        # create notification object
        toast = Notification(
            app_id = "News Notifier",
            title = title,
            msg = message,
            icon = ICON_PATH if os.path.exists(ICON_PATH) else None,
            duration = "short"
        )
        
        # show notification on screen
        toast.show()

        # short delay between notifications
        time.sleep(15)

if __name__ == "__main__":
    notify_me()
