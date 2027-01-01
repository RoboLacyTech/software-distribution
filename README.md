<p align="center">
  <a href="https://robolacytech.com/">
    <img src="assets/banner.jpg" alt="RoboLacyTech — simulation tools for learning, creating and automating" width="100%">
  </a>
</p>

<h1 align="center">RoboLacyTech Software Distribution</h1>

<p align="center">
  Official downloads of RoboLacyTech programs, tools and libraries.
</p>

<p align="center">
  <a href="https://robolacytech.com/"><b>Website</b></a> &nbsp;·&nbsp;
  <a href="https://robolacytech.com/software/"><b>Software</b></a> &nbsp;·&nbsp;
  <a href="https://robolacytech.com/docs/protocode/"><b>Documentation</b></a> &nbsp;·&nbsp;
  <a href="https://www.youtube.com/@lacyrobot2494"><b>YouTube</b></a> &nbsp;·&nbsp;
  <a href="https://www.patreon.com/c/TEAMROBOT"><b>Patreon</b></a>
</p>

RoboLacyTech builds industrial simulation software for education and professional training: program PLCs, build automated production lines and test pneumatic circuits without physical hardware. This is the official place to find RoboLacyTech software, together with the tools and libraries that connect it to your own projects.

## Applications

Desktop programs for Windows 10 and Windows 11 (64-bit).

<table>
  <tr>
    <td width="45%" valign="top">
      <a href="https://robolacytech.com/software/protocode/"><img src="assets/software/protocode.jpg" alt="ProtoCode — PLC code prototyping" width="100%"></a>
    </td>
    <td valign="top">
      <h3>ProtoCode</h3>
      <p><b>Program, test and simulate PLCs in all four IEC 61131-3 languages.</b></p>
      <p>Write Ladder, FBD, Grafcet/SFC or Structured Text, compile it and watch your program run live on a built-in virtual PLC. Includes 150+ standard blocks, watch and force tables, example templates and PLC Link to control IndustryLab machines.</p>
      <p>
        <a href="https://robolacytech.itch.io/protocode"><b>Download</b></a> ·
        <a href="https://robolacytech.com/software/protocode/">Overview</a> ·
        <a href="https://robolacytech.com/docs/protocode/">Documentation</a> ·
        <a href="https://www.youtube.com/watch?v=5jW32hjP3J4">Video</a>
      </p>
    </td>
  </tr>
  <tr>
    <td width="45%" valign="top">
      <a href="https://robolacytech.com/software/industrylab-3d/"><img src="assets/software/industrylab-3d.jpg" alt="IndustryLab 3D — industrial 3D simulation" width="100%"></a>
    </td>
    <td valign="top">
      <h3>IndustryLab 3D</h3>
      <p><b>Build and simulate industrial automation cells in 3D.</b></p>
      <p>Assemble production lines with conveyors, sensors, sorters, operator panels and industrial robots. Teach the robots their targets, wire everything to a virtual PLC and control the machine from ProtoCode, Siemens S7, Modbus TCP or OPC UA.</p>
      <p>
        <a href="https://robolacytech.itch.io/industrylab-industrial-automation-simulator-3d"><b>Download</b></a> ·
        <a href="https://robolacytech.com/software/industrylab-3d/">Overview</a> ·
        <a href="https://robolacytech.com/docs/industrylab-3d/">Documentation</a> ·
        <a href="https://www.youtube.com/watch?v=XeSMcTRf2WI">Video</a>
      </p>
    </td>
  </tr>
  <tr>
    <td width="45%" valign="top">
      <a href="https://robolacytech.com/software/industrylab-fluid/"><img src="assets/software/industrylab-fluid.jpg" alt="IndustryLab Fluid — fluid systems simulator" width="100%"></a>
    </td>
    <td valign="top">
      <h3>IndustryLab Fluid</h3>
      <p><b>Design and simulate pneumatic and electro-pneumatic circuits in 3D.</b></p>
      <p>Build circuits on a 3D training panel with real components, see the 2D ISO schematic draw itself and run the simulation to watch air, valves and cylinders move. Add solenoid valves and sensors and control them from a PLC programmed in ProtoCode.</p>
      <p>
        <a href="https://robolacytech.itch.io/industrylab-fluid"><b>Download</b></a> ·
        <a href="https://robolacytech.com/software/industrylab-fluid/">Overview</a> ·
        <a href="https://robolacytech.com/docs/industrylab-fluid/">Documentation</a> ·
        <a href="https://www.youtube.com/watch?v=TOItOyFeWQo">Video</a>
      </p>
    </td>
  </tr>
</table>

## Tools & Libraries

<table>
  <tr>
    <td width="96" valign="top">
      <img src="assets/icons/robolacytech.png" alt="RoboLacyTech CLI" width="80">
    </td>
    <td valign="top">
      <h3>RoboLacyTech CLI</h3>
      <p>Unified command-line interface for controlling and automating RoboLacyTech software through AI agents, scripts, and external tools.</p>
      <p>Run it as the <code>robolacytech</code> command. It currently controls ProtoCode (create projects, write programs, compile, simulate and read or force values) and is designed to integrate the other RoboLacyTech programs progressively.</p>
      <p>
        <b>Download 1.1.0:</b>
        <a href="https://github.com/RoboLacyTech/software-distribution/releases/download/robolacytech-cli-v1.1.0/robolacytech-cli-1.1.0-windows-x64.zip"><b>Windows x64</b></a> ·
        <a href="https://github.com/RoboLacyTech/software-distribution/releases/download/robolacytech-cli-v1.1.0/robolacytech-cli-1.1.0-linux-x64.zip"><b>Linux x64</b></a>
        <br>
        <a href="https://github.com/RoboLacyTech/software-distribution/releases/tag/robolacytech-cli-v1.1.0">Release notes</a> ·
        <a href="https://robolacytech.com/docs/protocode/guide/automation/">Documentation (ProtoCode automation)</a>
      </p>
    </td>
  </tr>
  <tr>
    <td width="96" valign="top">
      <img src="assets/icons/robolacytech.png" alt="RoboLacyTech Arduino Library" width="80">
    </td>
    <td valign="top">
      <h3>RoboLacyTech Arduino Library</h3>
      <p>Connect your Arduino boards to RoboLacyTech software through named variables over a serial connection.</p>
      <p>
        <b>Download 0.1.0:</b> <a href="https://github.com/RoboLacyTech/software-distribution/releases/download/robolacytech-arduino-v0.1.0/robolacytech-arduino-0.1.0.zip"><b>Arduino library (.zip)</b></a> · <a href="https://github.com/RoboLacyTech/software-distribution/releases/tag/robolacytech-arduino-v0.1.0">Release notes</a>
      </p>
    </td>
  </tr>
</table>

New versions are published on the [Releases](https://github.com/RoboLacyTech/software-distribution/releases) page of this repository.

## Support & Resources

- **Website:** [robolacytech.com](https://robolacytech.com/)
- **Documentation:** [ProtoCode](https://robolacytech.com/docs/protocode/) · [IndustryLab 3D](https://robolacytech.com/docs/industrylab-3d/) · [IndustryLab Fluid](https://robolacytech.com/docs/industrylab-fluid/)
- **YouTube:** [@lacyrobot2494](https://www.youtube.com/@lacyrobot2494)
- **Patreon:** [TEAMROBOT](https://www.patreon.com/c/TEAMROBOT), early access to programs and development updates
- **Instagram:** [@lacyrobot](https://www.instagram.com/lacyrobot/)
- **Contact:** [contact@robolacytech.com](mailto:contact@robolacytech.com) · [contact page](https://robolacytech.com/contact/)

---

<p align="center"><sub>© RoboLacyTech. Each program is subject to the license included with it.</sub></p>
