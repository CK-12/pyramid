import argparse
from importlib.metadata import distributions, version as metadata_version
from operator import itemgetter
import platform
import sys


def out(*args):  # pragma: no cover
    for arg in args:
        sys.stdout.write(arg)
        sys.stdout.write(' ')
    sys.stdout.write('\n')


def get_parser():
    parser = argparse.ArgumentParser(
        description="Show Python distribution versions and locations in use"
    )
    return parser


def main(
    argv=sys.argv,
    platform=platform.platform,
    out=out,
    distributions=distributions,
    version=metadata_version,
):
    # all args except argv are for unit testing purposes only
    parser = get_parser()
    parser.parse_args(argv[1:])
    packages = []
    for distribution in distributions():
        name = getattr(distribution, 'project_name', None) or distribution.metadata.get('Name', distribution.name)
        if name:
            loc = getattr(distribution, 'location', None) or str(distribution.locate_file('.'))
            packages.append(
                {
                    'version': distribution.version,
                    'lowername': name.lower(),
                    'name': name,
                    'location': loc,
                }
            )
    packages = sorted(packages, key=itemgetter('lowername'))
    pyramid_version = version('pyramid')
    plat = platform()
    out('Pyramid version:', pyramid_version)
    out('Platform:', plat)
    out('Packages:')
    for package in packages:
        out(' ', package['name'], package['version'])
        out('   ', package['location'])


if __name__ == '__main__':  # pragma: no cover
    sys.exit(main() or 0)
