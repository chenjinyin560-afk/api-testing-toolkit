#!/usr/bin/env python3
"""
API Testing Toolkit - API测试工具

功能：
- HTTP请求测试
- 多种请求方法
- 响应分析
- 性能测试
- 批量测试
"""

import argparse
import json
import time
import re
from urllib.parse import urlparse
from datetime import datetime
import statistics


class APITestingToolkit:
    """API测试工具核心类"""

    def __init__(self):
        self.results = []

    def test_endpoint(self, url, method='GET', headers=None, data=None, timeout=10):
        """测试单个API端点"""
        import urllib.request
        import urllib.error

        start_time = time.time()
        result = {
            'url': url,
            'method': method,
            'success': False,
            'status_code': None,
            'response_time': None,
            'response_size': None,
            'error': None,
            'response_headers': {},
            'response_body': None
        }

        try:
            # 准备请求
            request_data = json.dumps(data).encode() if data else None

            if headers is None:
                headers = {}

            req = urllib.request.Request(
                url,
                data=request_data,
                headers=headers,
                method=method
            )

            # 发送请求
            with urllib.request.urlopen(req, timeout=timeout) as response:
                response_time = time.time() - start_time
                response_data = response.read()

                result['status_code'] = response.getcode()
                result['response_time'] = round(response_time * 1000, 2)  # 毫秒
                result['response_size'] = len(response_data)
                result['success'] = 200 <= response.getcode() < 300

                # 提取响应头
                result['response_headers'] = dict(response.headers)

                # 尝试解析JSON响应
                try:
                    result['response_body'] = json.loads(response_data.decode())
                except:
                    result['response_body'] = response_data.decode()[:1000]  # 限制长度

        except urllib.error.HTTPError as e:
            response_time = time.time() - start_time
            result['status_code'] = e.code
            result['response_time'] = round(response_time * 1000, 2)
            result['error'] = f"HTTP Error: {e.code}"
            result['response_body'] = e.read().decode()[:1000] if hasattr(e, 'read') else None

        except urllib.error.URLError as e:
            response_time = time.time() - start_time
            result['error'] = f"URL Error: {e.reason}"
            result['response_time'] = round(response_time * 1000, 2)

        except Exception as e:
            response_time = time.time() - start_time
            result['error'] = f"Error: {str(e)}"
            result['response_time'] = round(response_time * 1000, 2)

        self.results.append(result)
        return result

    def print_result(self, result):
        """打印测试结果"""
        status_icon = "✅" if result['success'] else "❌"

        print(f"\n{status_icon} {result['method']} {result['url']}")
        print(f"   状态码: {result['status_code'] or 'N/A'}")
        print(f"   响应时间: {result['response_time']}ms")
        print(f"   响应大小: {result['response_size'] or 0} bytes")

        if result['error']:
            print(f"   错误: {result['error']}")

        if result['response_headers']:
            print(f"   响应头: {len(result['response_headers'])}个")

        if result['response_body']:
            body_preview = str(result['response_body'])[:200]
            print(f"   响应体: {body_preview}...")

    def run_batch_test(self, config_file):
        """运行批量测试"""
        try:
            with open(config_file, 'r', encoding='utf-8') as f:
                tests = json.load(f)
        except Exception as e:
            print(f"❌ 读取配置文件失败: {e}")
            return

        print(f"\n🧪 批量API测试")
        print(f"{'='*60}")
        print(f"📁 配置文件: {config_file}")
        print(f"🧪 测试数量: {len(tests)}\n")

        for i, test in enumerate(tests, 1):
            print(f"\n测试 {i}/{len(tests)}:")
            result = self.test_endpoint(
                url=test.get('url'),
                method=test.get('method', 'GET'),
                headers=test.get('headers'),
                data=test.get('data'),
                timeout=test.get('timeout', 10)
            )
            self.print_result(result)

        self.print_summary()

    def performance_test(self, url, method='GET', iterations=10, concurrency=1):
        """性能测试"""
        print(f"\n⚡ 性能测试")
        print(f"{'='*60}")
        print(f"🌐 URL: {url}")
        print(f"📊 迭代次数: {iterations}")
        print(f"🔄 并发数: {concurrency}\n")

        times = []
        successes = 0
        failures = 0

        for i in range(iterations):
            result = self.test_endpoint(url, method)
            times.append(result['response_time'] or 0)

            if result['success']:
                successes += 1
            else:
                failures += 1

            print(f"  {i+1}/{iterations}: {result['response_time']}ms ({'✅' if result['success'] else '❌'})")

        if times:
            print(f"\n📊 性能统计:")
            print(f"   总请求: {iterations}")
            print(f"   成功: {successes}")
            print(f"   失败: {failures}")
            print(f"   成功率: {(successes/iterations*100):.1f}%")
            print(f"   最小: {min(times):.2f}ms")
            print(f"   最大: {max(times):.2f}ms")
            print(f"   平均: {statistics.mean(times):.2f}ms")
            print(f"   中位数: {statistics.median(times):.2f}ms")

            if len(times) > 1:
                print(f"   标准差: {statistics.stdev(times):.2f}ms")

        return {
            'iterations': iterations,
            'successes': successes,
            'failures': failures,
            'success_rate': (successes/iterations*100) if iterations else 0,
            'min_time': min(times) if times else 0,
            'max_time': max(times) if times else 0,
            'avg_time': statistics.mean(times) if times else 0,
            'median_time': statistics.median(times) if times else 0,
        }

    def print_summary(self):
        """打印测试摘要"""
        if not self.results:
            return

        total = len(self.results)
        successes = sum(1 for r in self.results if r['success'])
        failures = total - successes

        response_times = [r['response_time'] for r in self.results if r['response_time']]

        print(f"\n{'='*60}")
        print(f"📊 测试摘要")
        print(f"{'='*60}")
        print(f"总测试数: {total}")
        print(f"成功: {successes} ({successes/total*100:.1f}%)")
        print(f"失败: {failures} ({failures/total*100:.1f}%)")

        if response_times:
            print(f"平均响应时间: {statistics.mean(response_times):.2f}ms")
            print(f"最快响应: {min(response_times):.2f}ms")
            print(f"最慢响应: {max(response_times):.2f}ms")

    def export_report(self, output_file):
        """导出测试报告"""
        report = {
            'timestamp': datetime.now().isoformat(),
            'total_tests': len(self.results),
            'successful_tests': sum(1 for r in self.results if r['success']),
            'failed_tests': sum(1 for r in self.results if not r['success']),
            'results': self.results
        }

        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(json.dumps(report, indent=2), encoding='utf-8')

        print(f"\n✅ 报告已导出: {output_file}")

        return report


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="API Testing Toolkit - API测试工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s test https://api.example.com/users              # 测试单个端点
  %(prog)s batch tests.json                               # 批量测试
  %(prog)s perf https://api.example.com/ping --iter 50     # 性能测试
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='可用命令')

    # test命令
    test_parser = subparsers.add_parser('test', help='测试单个端点')
    test_parser.add_argument('url', help='API URL')
    test_parser.add_argument('--method', '-m', default='GET',
                          choices=['GET', 'POST', 'PUT', 'DELETE', 'PATCH'],
                          help='HTTP方法')
    test_parser.add_argument('--data', '-d', help='请求数据（JSON）')
    test_parser.add_argument('--header', '-H', action='append', help='请求头（可多次使用）')
    test_parser.add_argument('--timeout', '-t', type=int, default=10, help='超时时间（秒）')

    # batch命令
    batch_parser = subparsers.add_parser('batch', help='批量测试')
    batch_parser.add_argument('config', help='配置文件（JSON格式）')

    # perf命令
    perf_parser = subparsers.add_parser('perf', help='性能测试')
    perf_parser.add_argument('url', help='API URL')
    perf_parser.add_argument('--method', '-m', default='GET',
                           choices=['GET', 'POST', 'PUT', 'DELETE', 'PATCH'],
                           help='HTTP方法')
    perf_parser.add_argument('--iter', '-i', type=int, default=10, help='迭代次数')
    perf_parser.add_argument('--concurrency', '-c', type=int, default=1, help='并发数')

    # export命令
    export_parser = subparsers.add_parser('export', help='导出报告')
    export_parser.add_argument('file', help='输出文件')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 0

    toolkit = APITestingToolkit()

    # 执行命令
    if args.command == 'test':
        headers = {}
        if args.header:
            for header in args.header:
                if ':' in header:
                    key, value = header.split(':', 1)
                    headers[key.strip()] = value.strip()

        data = json.loads(args.data) if args.data else None

        result = toolkit.test_endpoint(
            url=args.url,
            method=args.method,
            headers=headers if headers else None,
            data=data,
            timeout=args.timeout
        )
        toolkit.print_result(result)

    elif args.command == 'batch':
        toolkit.run_batch_test(args.config)

    elif args.command == 'perf':
        toolkit.performance_test(args.url, args.method, args.iter, args.concurrency)

    elif args.command == 'export':
        toolkit.export_report(args.file)

    return 0


if __name__ == '__main__':
    import sys
    sys.exit(main())
