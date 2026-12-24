import sqlite3
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from app.analytics.models.request import ReservationQuery
from app.analytics.query.sqlite_backend import SQLiteBackend
from app.analytics.resolution.service import BusinessResolver
from app.analytics.service import AnalyticsService
from app.graph.nodes.resolve import run
from app.settings import Settings


class CampaignSuggestions(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.db = SQLiteBackend(Settings(
            app_env='test', backend='sqlite', knowledge_dir=Path(tmp.name),
            sqlite_path=Path(tmp.name) / 'test.db', openai_api_key=None,
        ))
        self.resolver = BusinessResolver(self.db)

    def lookup(self, **changes):
        fields = dict(country_code='DE', product_id='P001', campaign_name='Unknown')
        return self.resolver.resolve(ReservationQuery(**{**fields, **changes}))

    def test_single_suggestion_requires_retry(self):
        state = run(self.resolver, {'query': dict(
            country='Germany', product='Phone Mi 17 Pro', campaign_name='Unknown'
        )})
        self.assertEqual(state['status'], 'clarification')
        self.assertNotIn('resolved_context', state)
        self.assertEqual([c['entity_id'] for c in state['candidates']], ['CMP001'])
        self.assertIn('Mi 17 Launch (2026-08-01, CMP001)', state['answer'])
        result = self.lookup(campaign_id='CMP001', campaign_name=None)
        self.assertEqual(result.status, 'resolved')
        self.assertIn('8 reserved users', AnalyticsService(self.db).run('reserved_users', result.context))

    def test_no_fallback_for_ids_or_incomplete_scope(self):
        for fields in [dict(campaign_id='BAD'), dict(country_code=None),
                       dict(product_id=None), dict(country_code='ZZ')]:
            result = self.lookup(**fields)
            self.assertEqual(result.status, 'not_found')
            self.assertFalse(result.candidates)

    def test_window_and_scope(self):
        with sqlite3.connect(self.db.path) as db:
            db.execute("UPDATE dim_campaign_df SET fdate='2026-05-31'")
            db.executemany("""
                INSERT INTO dim_campaign_df
                (fcampaign_id, fcampaign_name, fstart_time, fproduct_id, fcountry_code)
                VALUES (?, 'Sale', ?, ?, ?)
            """, [
                ('A', '2026-02-27', 'P001', 'DE'),
                ('B', '2026-02-28', 'P001', 'DE'),
                ('C', '2026-05-31', 'P001', 'DE'),
                ('D', '2026-06-01', 'P001', 'DE'),
                ('E', '2026-05-18', 'P002', 'DE'),
                ('F', '2026-05-18', 'P001', 'SG'),
            ])
        result = self.lookup()
        self.assertEqual([c.entity_id for c in result.candidates], ['C', 'B'])
        self.assertEqual(self.lookup(product_id='P002', country_code='SG').status, 'not_found')

    def test_existing_matches_take_priority(self):
        self.assertEqual(self.lookup(campaign_name='Mi 17 Launch').status, 'resolved')
        result = self.lookup(campaign_name='a')
        self.assertEqual(result.status, 'clarification')
        self.assertIn('Multiple campaigns', result.message)
