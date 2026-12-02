import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Composition, Img, OffthreadVideo, interpolate, registerRoot, useCurrentFrame, staticFile, delayRender, continueRender, cancelRender} from 'remotion';

type Props = {
  title: string;
  caption: string;
  accent: string;
  background: string;
  fontFamily: string;
  fontUrl?: string;
  rtl: boolean;
  images: string[];
  backgroundVideo?: string;
  foregroundVideo?: string;
};
const defaults: Props = {
  title: 'YOUR MAIN POINT', caption: 'Your supporting phrase',
  accent: '#34D399', background: '#111111', fontFamily: 'EmbeddedInter', fontUrl: 'fonts/Inter.ttf',
  rtl: false, images: []
};
const asset = (src: string) => /^(https?:|data:|blob:)/.test(src) ? src : staticFile(src);
const Media = ({src, style}: {src: string; style?: React.CSSProperties}) =>
  /\.(mp4|webm|mov)(\?|$)/i.test(src)
    ? <OffthreadVideo src={asset(src)} muted style={style}/>
    : <Img src={asset(src)} style={style}/>;

const Graphic = ({mode, ...props}: Props & {mode: string}) => {
  const f = useCurrentFrame();
  const [fontHandle] = useState(() => delayRender('Loading selected local font'));
  useEffect(() => {
    let active = true;
    const load = async () => {
      if (props.fontUrl) {
        const font = new FontFace(props.fontFamily, 'url("' + asset(props.fontUrl) + '")');
        await font.load();
        (document.fonts as FontFaceSet & {add: (font: FontFace) => FontFaceSet}).add(font);
        await document.fonts.ready;
      }
      if (active) continueRender(fontHandle);
    };
    load().catch((error) => cancelRender(error));
    return () => { active = false; };
  }, [props.fontFamily, props.fontUrl, fontHandle]);
  const enter = interpolate(f, [0, 12], [0, 1], {extrapolateRight: 'clamp'});
  const exit = interpolate(f, [76, 90], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const images = props.images;
  const textStyle: React.CSSProperties = {
    fontFamily: props.fontFamily, direction: props.rtl ? 'rtl' : 'ltr',
    color: 'white', textAlign: 'center', lineHeight: props.rtl ? 1.8 : 1.15,
  };
  const card = (i: number, style: React.CSSProperties) => (
    <div key={i} style={{position:'absolute', borderRadius:28, overflow:'hidden',
      background:'rgba(255,255,255,.12)', border:'2px solid rgba(255,255,255,.5)',
      boxShadow:'0 0 25px '+props.accent+'55', ...style}}>
      {images.length > 0 ? <Media src={images[i % images.length]} style={{width:'100%',height:'100%',objectFit:'cover'}}/> :
        <div style={{...textStyle, padding:24, fontSize:28}}>{props.caption}</div>}
    </div>
  );
  const content = () => {
    if (mode === 'orbit') {
      return Array.from({length:6},(_,i) => {
        // Projected ellipse adapted from inspiriflow/awesome-motion-graphics.
        const angle = (i / 6 + f / 180) * Math.PI * 2;
        const depth = Math.cos(angle);
        return card(i,{left:440+Math.sin(angle)*360, top:970+depth*430,
          width:200,height:320,transform:'scale('+(0.75+0.25*(depth+1)/2)+')',
          zIndex:depth>0?3:1,opacity:enter*exit});
      });
    }
    if (mode === 'wall') {
      return Array.from({length:9},(_,i)=>card(i,{left:45+(i%3)*335,
        top:210+Math.floor(i/3)*470+Math.sin(f/40+(i%3))*20,
        width:315,height:440,opacity:enter*exit,zIndex:1}));
    }
    if (mode === 'zoom') {
      return Array.from({length:6},(_,i)=>{
        const scale = Math.pow(0.62,i-(f%90)/90);
        return card(i,{left:0,top:0,width:1080,height:1920,
          transform:'scale('+scale+')',zIndex:6-i,opacity:enter*exit});
      });
    }
    if (mode === 'caption') {
      return <div style={{...textStyle,position:'absolute',left:110,right:110,top:1320,
        fontSize:64,fontWeight:700,opacity:enter*exit,textShadow:'0 3px 8px black'}}>
        {props.caption}<div style={{color:props.accent,fontSize:90}}>{props.title}</div>
      </div>;
    }
    if (mode === 'panels') {
      return [0,1,2].map(i=>card(i,{left:100+i*275,top:480+i*150,width:300,height:440,
        transform:'translateY('+((1-enter)*100)+'px) rotate('+((i-1)*8)+'deg)',
        opacity:enter*exit,zIndex:3-i}));
    }
    return <div style={{...textStyle, position:'absolute',left:100,right:100,
      top:mode==='behind'?400:600,fontSize:130,fontWeight:900,color:props.accent,
      opacity:enter*exit,transform:'translateY('+((1-enter)*100)+'px)',zIndex:1}}>
      {props.title}
      {mode!=='behind' && <div style={{fontSize:52,color:'white',marginTop:40}}>{props.caption}</div>}
    </div>;
  };
  if (mode === 'behind' && !props.foregroundVideo) {
    throw new Error('TextBehind requires foregroundVideo with validated alpha and original face pixels.');
  }
  return <AbsoluteFill style={{background:props.background,overflow:'hidden'}}>
    {props.backgroundVideo && <Media src={props.backgroundVideo} style={{position:'absolute',width:'100%',height:'100%',objectFit:'contain',zIndex:0}}/>}
    {content()}
    {props.foregroundVideo && <Media src={props.foregroundVideo} style={{position:'absolute',width:'100%',height:'100%',objectFit:'contain',zIndex:2}}/>}
  </AbsoluteFill>;
};
const variants = [
  ['HookTitle','title'],['KeywordCaption','caption'],['GlassPanels','panels'],
  ['ReelOrbit','orbit'],['ReelWall','wall'],['NestedZoom','zoom'],['TextBehind','behind']
];
const Root = () => <>{variants.map(([id,mode]) => <Composition key={id} id={id}
  component={(props:Props)=><Graphic {...props} mode={mode}/>}
  durationInFrames={90} fps={30} width={1080} height={1920} defaultProps={defaults}/>)}</>;
registerRoot(Root);
