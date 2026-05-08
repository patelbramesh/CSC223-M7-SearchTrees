# -----------------------------------------------------------
# Name: Bramesh Patel
# Date: 05/08/2026
# File: schedule_item.py
# Description:
# This file defines the ScheduleItem class used
# in the Course Schedule Trees project.
#
# Each object stores one course record loaded
# from the CSV file.
# -----------------------------------------------------------

from dataclasses import dataclass


@dataclass
class ScheduleItem:
    """
    Represents one course schedule entry.
    """

    subject: str
    catalog: str
    section: str
    component: str
    session: str
    units: int
    total_enrollment: int
    capacity_enrollment: int
    instructor: str

    def get_key(self):
        """
        Creates a unique key for tree storage.
        """

        return f"{self.subject}_{self.catalog}_{self.section}"

    def print_item(self):
        """
        Prints formatted course information.
        """

        print(
            f"{self.subject:<8}"
            f"{self.catalog:<10}"
            f"{self.section:<10}"
            f"{self.component:<12}"
            f"{self.session:<10}"
            f"{self.units:<8}"
            f"{self.total_enrollment:<10}"
            f"{self.capacity_enrollment:<10}"
            f"{self.instructor}"
        )