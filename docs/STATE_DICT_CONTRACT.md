# State dictionary contract

Generated from frozen source using the supplied exact config. The user reports
1:1 EMA/source key and shape equality; real binary validation was not executed
in this sandbox. All 201 EMA tensors were reported float32. RoPE caches are
nonpersistent; the release has NO model mapping.

| Parameter/EMA shadow key | Shape | Elements |
|---|---|---:|
| `register` | `[4, 1024]` | 4096 |
| `head_bias` | `[2048]` | 2048 |
| `in_proj.weight` | `[1024, 5]` | 5120 |
| `in_proj.bias` | `[1024]` | 1024 |
| `role_emb.weight` | `[2, 1024]` | 2048 |
| `calendar.clock_proj.weight` | `[1024, 16]` | 16384 |
| `calendar.clock_proj.bias` | `[1024]` | 1024 |
| `calendar.sess_fc1.weight` | `[256, 2]` | 512 |
| `calendar.sess_fc1.bias` | `[256]` | 256 |
| `calendar.sess_fc2.weight` | `[1024, 256]` | 262144 |
| `calendar.sess_fc2.bias` | `[1024]` | 1024 |
| `calendar.dow.weight` | `[7, 1024]` | 7168 |
| `calendar.event.weight` | `[3, 1024]` | 3072 |
| `calendar.month.weight` | `[12, 1024]` | 12288 |
| `calendar.yday_proj.weight` | `[1024, 8]` | 8192 |
| `calendar.yday_proj.bias` | `[1024]` | 1024 |
| `cond_emb.market.weight` | `[16, 1024]` | 16384 |
| `cond_emb.sector.weight` | `[64, 1024]` | 65536 |
| `cond_emb.scale.weight` | `[16, 1024]` | 16384 |
| `cond_emb.inst.weight` | `[8192, 512]` | 4194304 |
| `cond_emb.inst_proj.weight` | `[1024, 512]` | 524288 |
| `t_emb.fc1.weight` | `[1024, 256]` | 262144 |
| `t_emb.fc1.bias` | `[1024]` | 1024 |
| `t_emb.fc2.weight` | `[1024, 1024]` | 1048576 |
| `t_emb.fc2.bias` | `[1024]` | 1024 |
| `adaln.w1.weight` | `[1024, 1024]` | 1048576 |
| `adaln.w1.bias` | `[1024]` | 1024 |
| `adaln.w2.weight` | `[6144, 1024]` | 6291456 |
| `adaln.w2.bias` | `[6144]` | 6144 |
| `adaln.w_head.weight` | `[2048, 1024]` | 2097152 |
| `adaln.w_head.bias` | `[2048]` | 2048 |
| `blocks.0.bias_i` | `[6144]` | 6144 |
| `blocks.0.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.0.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.0.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.0.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.0.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.0.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.0.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.1.bias_i` | `[6144]` | 6144 |
| `blocks.1.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.1.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.1.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.1.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.1.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.1.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.1.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.2.bias_i` | `[6144]` | 6144 |
| `blocks.2.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.2.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.2.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.2.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.2.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.2.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.2.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.3.bias_i` | `[6144]` | 6144 |
| `blocks.3.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.3.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.3.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.3.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.3.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.3.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.3.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.4.bias_i` | `[6144]` | 6144 |
| `blocks.4.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.4.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.4.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.4.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.4.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.4.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.4.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.5.bias_i` | `[6144]` | 6144 |
| `blocks.5.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.5.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.5.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.5.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.5.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.5.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.5.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.6.bias_i` | `[6144]` | 6144 |
| `blocks.6.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.6.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.6.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.6.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.6.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.6.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.6.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.7.bias_i` | `[6144]` | 6144 |
| `blocks.7.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.7.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.7.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.7.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.7.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.7.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.7.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.8.bias_i` | `[6144]` | 6144 |
| `blocks.8.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.8.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.8.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.8.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.8.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.8.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.8.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.9.bias_i` | `[6144]` | 6144 |
| `blocks.9.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.9.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.9.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.9.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.9.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.9.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.9.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.10.bias_i` | `[6144]` | 6144 |
| `blocks.10.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.10.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.10.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.10.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.10.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.10.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.10.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.11.bias_i` | `[6144]` | 6144 |
| `blocks.11.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.11.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.11.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.11.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.11.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.11.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.11.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.12.bias_i` | `[6144]` | 6144 |
| `blocks.12.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.12.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.12.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.12.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.12.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.12.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.12.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.13.bias_i` | `[6144]` | 6144 |
| `blocks.13.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.13.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.13.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.13.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.13.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.13.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.13.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.14.bias_i` | `[6144]` | 6144 |
| `blocks.14.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.14.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.14.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.14.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.14.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.14.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.14.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.15.bias_i` | `[6144]` | 6144 |
| `blocks.15.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.15.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.15.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.15.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.15.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.15.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.15.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.16.bias_i` | `[6144]` | 6144 |
| `blocks.16.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.16.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.16.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.16.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.16.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.16.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.16.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.17.bias_i` | `[6144]` | 6144 |
| `blocks.17.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.17.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.17.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.17.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.17.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.17.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.17.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.18.bias_i` | `[6144]` | 6144 |
| `blocks.18.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.18.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.18.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.18.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.18.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.18.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.18.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.19.bias_i` | `[6144]` | 6144 |
| `blocks.19.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.19.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.19.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.19.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.19.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.19.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.19.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.20.bias_i` | `[6144]` | 6144 |
| `blocks.20.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.20.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.20.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.20.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.20.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.20.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.20.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `out_proj.weight` | `[5, 1024]` | 5120 |
| `out_proj.bias` | `[5]` | 5 |
