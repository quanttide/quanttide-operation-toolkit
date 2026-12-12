package quanttide_operation_test

import (
	"testing"

	quanttide_operation "github.com/quanttide/quanttide-operation-toolkit/packages/go/pkg"
)

func TestDomain(t *testing.T) {
	if quanttide_operation.Domain != "product-operation" {
		t.Fatalf("领域英文名不符：%s", quanttide_operation.Domain)
	}
}

func TestVersion(t *testing.T) {
	if quanttide_operation.Version != "0.0.0" {
		t.Fatalf("包版本不符：%s", quanttide_operation.Version)
	}
}
