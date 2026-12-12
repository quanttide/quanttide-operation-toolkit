# quanttide-operation Go 包

产品运营标准库（Go 包）——产品运营领域的共享能力。

## 安装

```bash
go get github.com/quanttide/quanttide-operation-toolkit/packages/go@v0.0.0
```

## 使用

```go
import quanttide_operation "github.com/quanttide/quanttide-operation-toolkit/packages/go/pkg"

fmt.Println(quanttide_operation.Domain, quanttide_operation.Version)
```

## 开发

```bash
go test ./...
go vet ./...
```

## 许可

[CC BY 4.0](../../LICENSE)
