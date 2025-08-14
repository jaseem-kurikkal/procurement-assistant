from pymongo import MongoClient
import calendar

# Assuming you have the MongoDB connection details
MONGO_URI = "mongodb://localhost:27017/"
DB_NAME = "procurement_db"
COLLECTION_NAME = "california_purchases"

class ProcurementAssistant:
    def __init__(self):
        self.client = MongoClient(MONGO_URI)
        self.db = self.client[DB_NAME]
        self.collection = self.db[COLLECTION_NAME]

    def get_total_spending(self, month=None, year=None):
        """
        Calculates total spending. If no month or year is given,
        it calculates the total for the entire dataset.
        """
        match_stage = {}
        if year:
            match_stage['Purchase Date'] = {'$regex': f'.* {year}'}
        if month:
            # Note: This is a basic way to get month abbreviation.
            # A more robust solution would be to use proper datetime objects.
            month_abbr = calendar.month_abbr[list(calendar.month_name).index(month.capitalize())]
            match_stage['Purchase Date'] = {'$regex': f'{month_abbr} .*'}

        pipeline = [
            # Only add a $match stage if a year or month was provided
            {'$match': match_stage} if match_stage else {},
            {'$group': {'_id': None, 'total': {'$sum': '$Amount'}}}
        ]
        
        # Remove empty dictionary from pipeline if match_stage was not used
        pipeline = [stage for stage in pipeline if stage]

        result = list(self.collection.aggregate(pipeline))
        return result[0]['total'] if result else 0

    def get_highest_spending_quarter(self, year=None):
        """Identifies the quarter with the highest spending."""
        pipeline = [
            {'$match': {'Purchase Date': {'$regex': f'.* {year}'} if year else {'$exists': True}}},
            {'$addFields': {
                'purchase_date': {'$dateFromString': {'dateString': '$Purchase Date', 'format': '%b %d %Y'}}
            }},
            {'$addFields': {
                'quarter': {'$trunc': {'$divide': [{'$month': '$purchase_date'}, 3.1]}}
            }},
            {'$group': {'_id': '$quarter', 'total': {'$sum': '$Amount'}}},
            {'$sort': {'total': -1}},
            {'$limit': 1}
        ]
        result = list(self.collection.aggregate(pipeline))
        return f"Q{result[0]['_id'] + 1}" if result else "N/A"

    def get_frequently_ordered_items(self, limit=5):
        """Finds the most frequently ordered line items."""
        pipeline = [
            {'$group': {'_id': '$Item Description', 'count': {'$sum': 1}}},
            {'$sort': {'count': -1}},
            {'$limit': limit}
        ]
        result = list(self.collection.aggregate(pipeline))
        return [item['_id'] for item in result]

    def close(self):
        self.client.close()