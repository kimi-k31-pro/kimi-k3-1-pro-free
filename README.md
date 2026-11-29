# kimi-k3-1-pro FREE

Desktop API client and configuration profile for Moonshot AI's open-weight **Kimi K3.1 Pro** (`moonshotai/Kimi-K3.1-Pro`), built on a `2.8T`-parameter sparse MoE backbone (`104B` active per token) with `1,048,576`-token **Gated DeepSeek Sparse Attention (Gated DSA)**.

<img width="516" height="387" alt="images1" src="https://github.com/user-attachments/assets/3757db12-9485-4940-be05-3170a121cf31" />
<img width="1586" height="992" alt="images2" src="https://github.com/user-attachments/assets/b9216a18-ea18-47aa-9563-f3f9923488ae" />

*Kimi K3.1 Pro local workspace*

---

### Pricing & Highspeed Tiers

- **Standard API**: `$2.00` input / `$10.00` output per MTok (down from `$3/$15` on K3) with `$0.20` cached reads.
- **Highspeed Variant**: Tuned for low-latency agentic loops and rapid multi-file coding sessions.
- **Modalities**: Native text, image, and video inputs under a modified MIT-style commercial open-weight license.

<img width="738" height="415" alt="images3" src="https://github.com/user-attachments/assets/0e3fe705-8f7d-4831-8b4b-6a30918a1822" />
<img width="2400" height="702" alt="images4" src="https://github.com/user-attachments/assets/5f8212f1-e38b-4331-9f04-3c6120926b71" />

---

### Benchmark Standing

Ranked as the leading open-weights model on the Artificial Analysis Intelligence Index and scoring ~`67%` on Terminal-Bench 4.0, with lower hallucination rates than K3 across long-horizon engineering, 3D generation, and financial analysis.

<img width="596" height="335" alt="images5" src="https://github.com/user-attachments/assets/488177dd-61a9-4451-b8a4-19ca739d4419" />
<img width="1280" height="720" alt="images6" src="https://github.com/user-attachments/assets/de634368-9587-4220-897f-b9dc66b3d9c0" />

---

### Quick API Call & Python Estimator

```bash
curl https://api.moonshot.ai/v1/chat/completions \
  -H "content-type: application/json" \
  -d '{"model":"kimi-k3.1-pro","max_tokens":32768}'
```

Estimate session costs offline with `kimi_client/rates.py` and review context presets in `configs/gated_dsa.yaml`.

<img width="752" height="408" alt="images7" src="https://github.com/user-attachments/assets/f5ef82c8-bc0f-4077-a354-fc18f3c9441e" />
