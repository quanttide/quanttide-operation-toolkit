import 'package:quanttide_operation/quanttide_operation.dart';
import 'package:test/test.dart';

void main() {
  test('领域英文名', () {
    expect(domain, 'product-operation');
  });

  test('包版本与 pubspec 一致', () {
    expect(version, '0.1.2');
  });
}
