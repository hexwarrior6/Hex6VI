// Optional registrations to place inside an existing Remotion Root.
import React from 'react';
import {Composition, Still} from 'remotion';
import {Hex6Cover, Hex6Title, Hex6Chapter, Hex6Label, Hex6Outro} from './Hex6Motion.js';
export function Hex6Compositions() {
  return React.createElement(React.Fragment, null,
    React.createElement(Still, {id: 'Hex6-Cover', component: Hex6Cover, width: 1920, height: 1080,
      defaultProps: {title: '向未知，\n再近一步', subtitle: 'HEX6 / FIELD NOTES', background: 'photo', theme: 'paper'}}),
    React.createElement(Composition, {id: 'Hex6-Title', component: Hex6Title, width: 1920, height: 1080, fps: 30, durationInFrames: 110,
      defaultProps: {title: '向未知，\n再近一步', subtitle: 'EXPLORE MORE. BUILD A BETTER ME.', background: 'photo', theme: 'paper', durationInFrames: 110}}),
    React.createElement(Composition, {id: 'Hex6-Chapter', component: Hex6Chapter, width: 1920, height: 1080, fps: 30, durationInFrames: 85,
      defaultProps: {title: '沿着山路，\n慢慢走', subtitle: 'A NEW CHAPTER / ON THE ROAD', background: 'photo', theme: 'paper', durationInFrames: 85}}),
    React.createElement(Composition, {id: 'Hex6-Label', component: Hex6Label, width: 1920, height: 1080, fps: 30, durationInFrames: 113,
      defaultProps: {title: '这一刻，值得停一下', subtitle: 'FIELD NOTE / 01', background: 'photo', theme: 'paper', durationInFrames: 113}}),
    React.createElement(Composition, {id: 'Hex6-Outro', component: Hex6Outro, width: 1920, height: 1080, fps: 30, durationInFrames: 104,
      defaultProps: {title: '探索更多，\n下次再见', subtitle: 'UNTIL THE NEXT JOURNEY.', background: 'photo', theme: 'paper', durationInFrames: 104}}),
  );
}
