# Collins et al. (2020): small source assets

Source: Collins GS, Patel N, Davison TM, Rae ASP, Morgan JV, Gulick SPS (2020). Dataset for "A steeply-inclined trajectory for the Chicxulub impact", version v1. Zenodo. https://doi.org/10.5281/zenodo.3667833. Associated paper: https://doi.org/10.1038/s41467-020-15269-x.

Dataset license: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Preserve original attribution and any notices within individual files. Original assets are unmodified; the acquisition helper is separate project code.

| Original asset | Listed size | Published MD5 |
|---|---:|---|
| inputfiles.tgz | 4.2 kB | 596df953b74f749d3dc44b1a24453659 |
| postprocessing.tgz | 10.3 kB | 09bae0317ffda885d6b69042e82cd0df |
| plot_frame.py | 5.6 kB | 1f3511e0c56077b39a400502e5488d24 |

Run `python chicxulub/collins-2020/fetch-small.py` from repository root to acquire and verify these three original files. The script caps each download at 100 kB and refuses to write a checksum mismatch. Existing files are verified rather than overwritten. The presence of the manifest and script alone does not imply acquisition succeeded. No numerical NPZ snapshots are included in this acquisition; the full archive is 10.1 GB. Direct downloads from the assistant execution environment failed on 2026-12-15 (DNS/network access). See actual file presence and checksum verification to determine acquisition status. Do not execute upstream code before inspecting it; iSALE3D itself is not included in these assets.
