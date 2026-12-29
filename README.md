# python-knock

Python の Web バックエンドをノック形式で学ぶためのリポジトリ。

## 環境構築

```bash
git clone https://github.com/Miree5808/python-knock.git
cd python-knock
uv sync          # 仮想環境を作り、依存パッケージを入れる
uv run pytest    # テストがすべて成功すれば完了
```

## 使い方

```bash
uv run pytest                    # テスト
uv run ruff check                # コードチェック
uv run ruff format --check       # フォーマット確認
```

各ノックのお題は `knockNN/README.md` に書いている。

## ロードマップ

### Stage 1: Python基礎

目標: 仕様を読み、関数として実装できる

- 変数、型、演算子、文字列操作
- 条件分岐、ループ
- list / dict / set / tuple の使い分け
- 関数(引数、戻り値、スコープ)
- 内包表記、`sorted`、ラムダ式

### Stage 2: 実務で必要なPython

目標: 壊れにくく読みやすいコードを書ける

- 例外処理(`try` / `except`、独自例外)
- クラス、dataclass
- 継承
- 型ヒント
- モジュール分割、import
- ファイル操作、JSON
- 日時
- デコレータ、コンテキストマネージャの仕組み
- 仮想環境とパッケージ管理(uv)

### Stage 3: WebとHTTPの基礎

目標: リクエストとレスポンスの流れを説明できる

- クライアントとサーバー、URLの構造
- HTTPメソッド(GET / POST / PUT / PATCH / DELETE)
- ステータスコード、ヘッダー、ボディ
- REST APIの設計

### Stage 4: FastAPIでAPI開発

目標: メモリ上のデータで CRUD API を作れる

- ルーティング、パスパラメータ、クエリパラメータ
- Pydanticによるリクエストとレスポンスの定義
- バリデーション
- エラーハンドリング
- 依存性注入(`Depends`)

### Stage 5: データベース

目標: データを永続化する API を作れる

- SQL基礎(SELECT / INSERT / UPDATE / DELETE)
- JOIN、GROUP BY
- テーブル設計(主キー、外部キー、正規化)
- SQLAlchemy(ORM)
- マイグレーション(Alembic)
- トランザクション、インデックス、N+1問題

### Stage 6: 認証とセキュリティ

目標: ログイン機能を安全に実装できる

- パスワードのハッシュ化
- セッション、JWT
- 認証と認可の違い、権限チェック
- SQLインジェクション、XSS、CSRF、CORS
- 環境変数による秘密情報の管理

### Stage 7: 品質と設計

目標: 他人が保守できるコードを書ける

- テスト(pytest、APIテスト)
- レイヤー分割(router / service / repository)
- ログ
- Git

### Stage 8: 運用と発展

目標: 作った API を公開して動かせる

- 非同期処理(`async` / `await`)
- Docker
- 外部API連携
- キャッシュ、バックグラウンド処理
- CI/CD、デプロイ
