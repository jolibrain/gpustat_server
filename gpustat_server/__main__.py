import json

from flask import Flask, Response, abort, request
from gpustat import GPUStatCollection

app = Flask('gpustat_server')


def date_handler(obj):
    if hasattr(obj, 'isoformat'):
        return obj.isoformat()
    else:
        raise TypeError(type(obj))


@app.route("/")
def gpustat_server():
    sources = app.config.get('ALLOWED_SOURCES')
    if sources and request.remote_addr not in sources:
        abort(403)

    stats = GPUStatCollection.new_query().jsonify()
    if app.config.get('METRICS_ONLY'):
        fields = ('index', 'name', 'uuid', 'utilization.gpu', 'temperature.gpu',
                  'memory.used', 'memory.total', 'power.draw', 'enforced.power.limit')
        stats = {
            'query_time': stats['query_time'],
            'gpus': [{k: gpu[k] for k in fields if k in gpu}
                     for gpu in stats['gpus']]
        }
    rep = Response(json.dumps(stats, default=date_handler),
                   mimetype='application/json')
    rep.headers = {**rep.headers,
                   **{'Access-Control-Allow-Origin': '*',
                      'Access-Control-Allow-Methods': 'GET'}}
    return rep


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Serve gpustat on given host:port")

    parser.add_argument("--host", default="localhost")
    parser.add_argument("--port", type=int, default=12345)

    parser.add_argument("--metrics-only", action="store_true",
                        help="Return device metrics without process or host data")
    parser.add_argument("--allow-source", action="append", metavar="IP",
                        help="Only serve these direct peer IPs (repeatable)")
    args = parser.parse_args()
    app.config.update(METRICS_ONLY=args.metrics_only,
                      ALLOWED_SOURCES=args.allow_source)
    app.run(host=args.host, port=args.port)
