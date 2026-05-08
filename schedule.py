# -----------------------------------------------------------
# Name: Bramesh Patel
# Date: 05/08/2026
# File: schedule.py
# Description:
# This file defines the Schedule class for the
# Course Schedule Trees project.
#
# The class loads course data from a CSV file
# and stores it using either a BSTMap or
# AVLTreeMap backend.
# -----------------------------------------------------------

import csv

from schedule_item import ScheduleItem
from search_trees import BSTMap
from search_trees import AVLTreeMap


class Schedule:
    """
    Manages course schedule data using
    BST or AVL tree storage.
    """

    def __init__(self, tree_type="bst"):
        """
        Creates the selected tree structure.
        """

        if tree_type.lower() == "avl":
            self.schedule_tree = AVLTreeMap()
        else:
            self.schedule_tree = BSTMap()

    def add_entry(self, item):
        """
        Adds a ScheduleItem into the tree.
        """

        key = item.get_key()

        self.schedule_tree.insert(key, item)

    def load_data(self, filename):
        """
        Loads course data from CSV file.
        """

        try:

            with open(
                filename,
                encoding="utf-8-sig",
                newline=""
            ) as csv_file:

                reader = csv.DictReader(csv_file)

                for row in reader:

                    item = ScheduleItem(
                        subject=row["Subject"],
                        catalog=row["Catalog"],
                        section=row["Section"],
                        component=row["Component"],
                        session=row["Session"],
                        units=int(float(row["Units"])),
                        total_enrollment=int(float(row["TotEnrl"])),
                        capacity_enrollment=int(float(row["CapEnrl"])),
                        instructor=row["Instructor"]
                    )

                    self.add_entry(item)

            print("\nSchedule data loaded successfully.")

        except FileNotFoundError:
            print("\nError: CSV file not found.")

        except Exception as error:
            print(f"\nError loading file: {error}")

    def print_header(self):
        """
        Prints report headers.
        """

        print(
            f"{'Subject':<8}"
            f"{'Catalog':<10}"
            f"{'Section':<10}"
            f"{'Component':<12}"
            f"{'Session':<10}"
            f"{'Units':<8}"
            f"{'TotEnrl':<10}"
            f"{'CapEnrl':<10}"
            f"{'Instructor'}"
        )

        print("-" * 95)

    def print_schedule(self, items=None):
        """
        Prints course schedule entries.
        """

        if items is None:

            items = [
                value
                for key, value
                in self.schedule_tree.inorder_items()
            ]

        self.print_header()

        for item in items:
            item.print_item()

    def find_by_subject(self, subject):
        """
        Finds courses by subject.
        """

        return [
            value
            for key, value
            in self.schedule_tree.inorder_items()
            if value.subject.lower() == subject.lower()
        ]

    def find_by_subject_catalog(
        self,
        subject,
        catalog
    ):
        """
        Finds courses by subject and catalog.
        """

        return [
            value
            for key, value
            in self.schedule_tree.inorder_items()
            if value.subject.lower() == subject.lower()
            and value.catalog == catalog
        ]

    def find_by_instructor_last_name(
        self,
        last_name
    ):
        """
        Finds courses by instructor last name.
        """

        return [
            value
            for key, value
            in self.schedule_tree.inorder_items()
            if last_name.lower()
            in value.instructor.lower()
        ]

    def get_tree_height(self):
        """
        Returns tree height.
        """

        return self.schedule_tree.height()