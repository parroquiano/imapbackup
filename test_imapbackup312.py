import logging
import unittest
from unittest.mock import Mock

import imapbackup312


class FolderDiscoveryTests(unittest.TestCase):
    def names(self, rows, thunderbird=False):
        server = Mock()
        server.list.return_value = ("OK", rows)
        return imapbackup312.get_names(server, thunderbird, True, True, logging.getLogger())

    def test_empty_list(self):
        self.assertEqual(self.names([None]), [])

    def test_short_row_does_not_hide_later_mailboxes(self):
        self.assertEqual(self.names([b'() "/"', b'() "/" INBOX']), [("INBOX", "INBOX.mbox")])

    def test_skip_container_but_keep_child(self):
        rows = [br'(\HasChildren \NoSelect) "/" "Work"', b'() "/" "Work/2026"']
        self.assertEqual(self.names(rows), [("Work/2026", "Work.2026.mbox")])
        self.assertEqual(self.names(rows, True), [("Work/2026", "Work.sbd/2026")])
