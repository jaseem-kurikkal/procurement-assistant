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
        Calculates total spending using robust date conversion. If no month or year is given,
        it calculates the total for the entire dataset.
        """
        pipeline = [
            # Ensure the date field exists and is not empty
            {'$match': {'Purchase Date': {'$exists': True, '$ne': ''}}},
            # Convert string to a BSON date object, this is the crucial step
            {'$addFields': {
                'purchase_date': {
                    '$dateFromString': {'dateString': '$Purchase Date', 'format': '%m/%d/%Y'}
                }
            }}
        ]

        # Conditionally build a $match stage if month or year are provided
        match_expressions = []
        if year:
            match_expressions.append({'$eq': [{'$year': '$purchase_date'}, year]})
        if month:
            # Get month number from calendar list (e.g., 'March' -> 3)
            month_number = list(calendar.month_name).index(month.capitalize())
            match_expressions.append({'$eq': [{'$month': '$purchase_date'}, month_number]})
        
        # Only add the match stage if there are conditions to apply
        if match_expressions:
            pipeline.append({
                '$match': {
                    '$expr': {
                        '$and': match_expressions
                    }
                }
            })

        # The final group stage to sum the amounts
        pipeline.append({'$group': {'_id': None, 'total': {'$sum': '$Amount'}}})

        result = list(self.collection.aggregate(pipeline))
        return result[0]['total'] if result and result[0]['total'] is not None else 0

    def get_highest_spending_quarter(self, year=None):
        """Identifies the quarter with the highest spending."""
        pipeline = [
            # First, match documents that have a valid date string
            {'$match': {'Purchase Date': {'$exists': True, '$ne': ''}}},
            {'$addFields': {
                # Convert the date string from MM/DD/YYYY format
                'purchase_date': {'$dateFromString': {'dateString': '$Purchase Date', 'format': '%m/%d/%Y'}}
            }},
            # Add a match stage for the year, if specified
            {'$match': {'$expr': {'$eq': [{'$year': '$purchase_date'}, year]}}} if year else {},
            {'$addFields': {
                'quarter': {'$trunc': {'$divide': [{'$month': '$purchase_date'}, 3.1]}}
            }},
            {'$group': {'_id': '$quarter', 'total': {'$sum': '$Amount'}}},
            {'$sort': {'total': -1}},
            {'$limit': 1}
        ]
        
        # Remove empty dictionary from pipeline if year was not used
        pipeline = [stage for stage in pipeline if stage]

        result = list(self.collection.aggregate(pipeline))
        return f"Q{int(result[0]['_id']) + 1}" if result else "N/A"

def get_frequently_ordered_items(self, limit=5):
        """Finds the most frequently ordered line items."""
        pipeline = [
            # Add this stage to filter out empty/null descriptions
            {'$match': {'Item Description': {'$nin': [None, ""]}}},
            {'$group': {'_id': '$Item Description', 'count': {'$sum': 1}}},
            {'$sort': {'count': -1}},
            {'$limit': limit}
        ]
        result = list(self.collection.aggregate(pipeline))
        return [item['_id'] for item in result]

