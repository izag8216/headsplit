[![header](../docs/header.svg)](https://github.com/izag8216/headsplit)

<div align="center">

[![Python 3.10%2B](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![MIT License](https://img.shields.io/badge/License-MIT-3DA639?style=for-the-badge)](LICENSE)

**Headline & Title A/B Variant Generator**

8つのコピーwritingフレームワークに基づき、スコア付きの見出しバリアントを生成。

[English](../README.md) | 日本語

</div>

---

## 特徴

- **8つのコピーwritingフレームワーク** — AIDA、PAS、4U、BAB、FAB、Question、How-To、Curiosity Gap
- **4次元スコアリング** — 感情的インパクト、明瞭さ、文字長最適化、フレームワーク適合度
- **3つのコマンド** — `generate`、`score`、`interactive`
- **完全オフライン** — APIキー不要、ネットワーク通信なし
- **JSON出力** — `--json-output` でパイプライン統合可能

## インストール

```bash
pip install headsplit
```

## 使い方

### 見出しバリアント生成

```bash
# トピックから10個のバリアントを生成
headsplit generate --topic "なぜ転職したか" --count 10

# 特定フレームワークで絞り込み
headsplit generate -t "生産性向上" -f aida -f pas -n 15

# JSON出力
headsplit generate -t "AIツール" -j
```

### 既存の見出しをスコアリング

```bash
headsplit score "より良いコードを書く10のコツ"
headsplit score "どうやってソフトウェアを改善するか" -f howto -j
```

### インタラクティブモード

```bash
headsplit interactive
headsplit interactive --source article.md
```

## スコアリング軸

| 軸 | 重み | 測定内容 |
|----|------|----------|
| 感情的インパクト | 30% | パワーワード、緊急性、数字の使用 |
| 明瞭さ | 25% | 単語数最適化、フィラーワード削減、疑問文検出 |
| 文字長最適化 | 20% | 理想範囲 30-65文字 |
| フレームワーク適合度 | 25% | フレームワークテンプレートとの一致度 |

## フレームワーク一覧

| フレームワーク | 戦略 |
|---------------|------|
| **AIDA** | 注意 -> 関心 -> 欲求 -> 行動 |
| **PAS** | 問題 -> 煽り -> 解決策 |
| **4U** | 有用、緊急、独自、超具体的 |
| **BAB** | ビフォー -> アフター -> ブリッジ |
| **FAB** | 特徴 -> 利点 → ベネフィット |
| **Question** | 好奇心を刺激する質問 |
| **How-To** | 直接的な手順の約束 |
| **Curiosity Gap** | 読者が埋めなければならない知識のギャップ |

## 開発

```bash
pip install -e ".[dev]"
pytest tests/ -v
pytest tests/ --cov=headsplit
```

## ライセンス

[MIT](../LICENSE) - fuku
