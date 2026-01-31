import xml.etree.ElementTree as ET

from datetime import datetime

class HealthDataParser:
    def __init__(self):
        self.export_path = "export.xml"
        self.tree = ET.parse(self.export_path)
        self.root = self.tree.getroot()

    def _get_all_steps(self) -> dict:
        raw_data = []
        for record in self.root.findall(".//Record[@type='HKQuantityTypeIdentifierStepCount']"):
            start_date = record.get('startDate')
            value = int(record.get('value'))
            calendar_date = start_date.split(" ")[0]
            raw_data.append((calendar_date, value))

        normalized_data = {}
        for record in raw_data:
            date, steps = record
            if date not in normalized_data:
                normalized_data[date] = steps
            else:
                normalized_data[date] += steps

        return normalized_data

    def get_highest_stepcount(self, maximum: int=5) -> list:
        all_steps = self._get_all_steps()
        sorted_list = sorted(all_steps, key=all_steps.get, reverse=True)
        top_items = sorted_list[0:maximum]

        return top_items
