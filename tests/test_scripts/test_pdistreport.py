import unittest


class TestPDistReportCommand(unittest.TestCase):
    def _callFUT(self, **kw):
        argv = []
        from pyramid.scripts.pdistreport import main

        return main(argv, **kw)

    def test_no_dists(self):
        def platform():
            return 'myplatform'

        def distributions():
            return ()

        def version(name):
            return '1'

        L = []

        def out(*args):
            L.extend(args)

        result = self._callFUT(
            platform=platform,
            out=out,
            distributions=distributions,
            version=version,
        )
        self.assertEqual(result, None)
        self.assertEqual(
            L,
            ['Pyramid version:', '1', 'Platform:', 'myplatform', 'Packages:'],
        )

    def test_with_dists(self):
        def platform():
            return 'myplatform'

        def distributions():
            return (DummyDistribution('abc'), DummyDistribution('def'))

        def version(name):
            return '1'

        L = []

        def out(*args):
            L.extend(args)

        result = self._callFUT(
            platform=platform,
            out=out,
            distributions=distributions,
            version=version,
        )
        self.assertEqual(result, None)
        self.assertEqual(
            L,
            [
                'Pyramid version:',
                '1',
                'Platform:',
                'myplatform',
                'Packages:',
                ' ',
                'abc',
                '1',
                '   ',
                '/projects/abc',
                ' ',
                'def',
                '1',
                '   ',
                '/projects/def',
            ],
        )


class DummyDistribution:
    def __init__(self, name):
        self.project_name = name
        self.version = '1'
        self.location = '/projects/%s' % name
