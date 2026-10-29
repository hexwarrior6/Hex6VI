import {Composition, Still} from "remotion";
import {Hex6Cover, Hex6Title, Hex6Chapter, Hex6Label, Hex6Outro} from "../../remotion/Hex6Motion";

// Keep registrations in TypeScript so Studio can persist edited default props.
// Shared artwork and animation remain in the canonical Remotion components.
export const RemotionRoot = () => (
  <>
    <Still id="Hex6-Cover" component={Hex6Cover} width={1920} height={1080}
      defaultProps={{title: "向未知，\n再近一步", subtitle: "HEX6 / FIELD NOTES", background: "photo", theme: "paper"}} />
    <Composition id="Hex6-Title" component={Hex6Title} width={1920} height={1080} fps={30} durationInFrames={110}
      defaultProps={{title: "向未知，\n再近一步", subtitle: "EXPLORE MORE. BUILD A BETTER ME.", background: "photo", theme: "paper", durationInFrames: 110}} />
    <Composition id="Hex6-Chapter" component={Hex6Chapter} width={1920} height={1080} fps={30} durationInFrames={85}
      defaultProps={{
        title: "沿着山路，\n慢慢走",
        subtitle: "A NEW CHAPTER / ON THE ROAD",
        background: "paper",
        theme: "ink",
        durationInFrames: 85,
      }} />
    <Composition id="Hex6-Label" component={Hex6Label} width={1920} height={1080} fps={30} durationInFrames={113}
      defaultProps={{title: "这一刻，值得停一下", subtitle: "FIELD NOTE / 01", background: "photo", theme: "paper", durationInFrames: 113}} />
    <Composition id="Hex6-Outro" component={Hex6Outro} width={1920} height={1080} fps={30} durationInFrames={104}
      defaultProps={{title: "探索更多，\n下次再见", subtitle: "UNTIL THE NEXT JOURNEY.", background: "photo", theme: "paper", durationInFrames: 104}} />
  </>
);
