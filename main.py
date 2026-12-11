"""Entry for make.fun bounty: Sauvage at Home: One DIY Recipe."""
import os
TEXT="Sauvage-inspired home blend (original, not the commercial formula). Concentrate for 10 ml: ambroxan 1.2 ml (10% in DPG), bergamot oil 0.9 ml, lavender oil 0.7 ml, Sichuan pepper oil 0.25 ml, star anise oil 0.12 ml, vanilla absolute 0.35 ml, Iso E Super 0.8 ml, hedione 0.6 ml, cedarwood 0.3 ml, DPG to 2.0 ml total concentrate. Order: dissolve ambroxan and vanilla in DPG first, add Iso E/hedione/cedar, then lavender, pepper, anise, bergamot last. Rest sealed, dark, 7 days, shaking daily. Dilute 2 ml concentrate into 8 ml perfumer's alcohol (20% parfum), macerate 14 more days, chill 24h, filter. Safety: patch-test 24h, keep away from flame (flammable alcohol), ventilate while blending, store cool/dark, never ingest, keep off broken skin."
def main():
    assert 1<=len(TEXT)<=1000
    out=os.environ.get("OUTPUT_DIR","/output")
    os.makedirs(out,exist_ok=True)
    open(os.path.join(out,"entry.txt"),"w",encoding="utf-8").write(TEXT)
if __name__=="__main__": main()
