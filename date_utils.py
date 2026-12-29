from dateutil.parser import isoparse
from datetime import timezone


def convert_to_utc(date_string):

    date = isoparse(date_string)

    return date.replace(
        tzinfo=timezone.utc
    ).isoformat()