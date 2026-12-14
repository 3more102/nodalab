module tt_um_alu_dgarciag44 (clk,
    ena,
    rst_n,
    ui_in,
    uio_in,
    uio_oe,
    uio_out,
    uo_out);
 input clk;
 input ena;
 input rst_n;
 input [7:0] ui_in;
 input [7:0] uio_in;
 output [7:0] uio_oe;
 output [7:0] uio_out;
 output [7:0] uo_out;

 wire \A[0] ;
 wire \A[1] ;
 wire \A[2] ;
 wire \A[3] ;
 wire \A[4] ;
 wire \A[5] ;
 wire \A[6] ;
 wire \A[7] ;
 wire \B[0] ;
 wire \B[1] ;
 wire \B[2] ;
 wire \B[3] ;
 wire \B[4] ;
 wire \B[5] ;
 wire \B[6] ;
 wire \B[7] ;
 wire _000_;
 wire _001_;
 wire _002_;
 wire _003_;
 wire _004_;
 wire _005_;
 wire _006_;
 wire _007_;
 wire _008_;
 wire _009_;
 wire _010_;
 wire _011_;
 wire _012_;
 wire _013_;
 wire _014_;
 wire _015_;
 wire _016_;
 wire _017_;
 wire _018_;
 wire _019_;
 wire _020_;
 wire _021_;
 wire _022_;
 wire _023_;
 wire _024_;
 wire _025_;
 wire _026_;
 wire _027_;
 wire _028_;
 wire _029_;
 wire _030_;
 wire _031_;
 wire _032_;
 wire _033_;
 wire _034_;
 wire _035_;
 wire _036_;
 wire _037_;
 wire _038_;
 wire _039_;
 wire _040_;
 wire _041_;
 wire _042_;
 wire _043_;
 wire _045_;
 wire _046_;
 wire _048_;
 wire clknet_1_1__leaf_clk;
 wire clknet_1_0__leaf_clk;
 wire clknet_0_clk;
 wire _057_;
 wire _058_;
 wire _059_;
 wire _060_;
 wire _061_;
 wire _062_;
 wire _064_;
 wire _065_;
 wire _066_;
 wire _067_;
 wire _068_;
 wire _069_;
 wire _070_;
 wire _071_;
 wire _072_;
 wire _073_;
 wire _074_;
 wire _075_;
 wire _076_;
 wire _077_;
 wire _078_;
 wire _079_;
 wire _080_;
 wire _081_;
 wire _082_;
 wire _083_;
 wire _084_;
 wire _085_;
 wire _086_;
 wire _087_;
 wire _088_;
 wire _089_;
 wire _090_;
 wire _091_;
 wire _092_;
 wire _093_;
 wire _094_;
 wire _095_;
 wire _096_;
 wire _097_;
 wire _098_;
 wire _099_;
 wire _100_;
 wire _101_;
 wire _102_;
 wire _103_;
 wire _104_;
 wire _105_;
 wire _106_;
 wire _107_;
 wire _108_;
 wire _109_;
 wire _110_;
 wire _111_;
 wire _112_;
 wire _113_;
 wire _114_;
 wire _115_;
 wire _116_;
 wire _117_;
 wire _118_;
 wire _119_;
 wire _120_;
 wire _121_;
 wire _122_;
 wire _123_;
 wire _124_;
 wire _125_;
 wire _126_;
 wire _127_;
 wire _128_;
 wire _129_;
 wire _130_;
 wire _131_;
 wire _132_;
 wire _133_;
 wire _134_;
 wire _135_;
 wire _136_;
 wire _137_;
 wire _138_;
 wire _139_;
 wire _140_;
 wire _141_;
 wire _142_;
 wire _143_;
 wire _144_;
 wire _145_;
 wire _146_;
 wire _147_;
 wire _148_;
 wire _149_;
 wire _150_;
 wire _151_;
 wire _152_;
 wire _153_;
 wire _154_;
 wire _155_;
 wire _156_;
 wire _157_;
 wire _158_;
 wire _159_;
 wire _160_;
 wire _161_;
 wire _162_;
 wire _163_;
 wire _164_;
 wire _165_;
 wire _166_;
 wire _167_;
 wire _168_;
 wire _169_;
 wire _170_;
 wire _171_;
 wire _172_;
 wire _173_;
 wire _174_;
 wire _175_;
 wire _176_;
 wire _177_;
 wire _178_;
 wire _179_;
 wire _180_;
 wire _181_;
 wire _182_;
 wire _183_;
 wire _184_;
 wire _185_;
 wire _186_;
 wire _187_;
 wire _188_;
 wire _189_;
 wire _190_;
 wire _191_;
 wire _192_;
 wire _193_;
 wire _194_;
 wire _195_;
 wire \alu.adder.C4 ;
 wire \alu.adder.Sum[0] ;
 wire \alu.adder.Sum[1] ;
 wire \alu.adder.Sum[2] ;
 wire \alu.adder.Sum[4] ;
 wire \alu.adder.Sum[5] ;
 wire \alu.adder.Sum[6] ;
 wire \alu.adder.cla_high.C[1] ;
 wire \alu.adder.cla_high.C[2] ;
 wire \alu.adder.cla_high.C[3] ;
 wire \alu.adder.cla_high.G_local[0] ;
 wire \alu.adder.cla_high.G_local[1] ;
 wire \alu.adder.cla_high.G_local[2] ;
 wire \alu.adder.cla_high.G_local[3] ;
 wire \alu.adder.cla_high.P_local[0] ;
 wire \alu.adder.cla_high.P_local[1] ;
 wire \alu.adder.cla_high.P_local[2] ;
 wire \alu.adder.cla_high.P_local[3] ;
 wire \alu.adder.cla_low.C[1] ;
 wire \alu.adder.cla_low.C[2] ;
 wire \alu.adder.cla_low.C[3] ;
 wire \alu.adder.cla_low.G_local[1] ;
 wire \alu.adder.cla_low.G_local[2] ;
 wire \alu.adder.cla_low.G_local[3] ;
 wire \alu.adder.cla_low.P_local[1] ;
 wire \alu.adder.cla_low.P_local[2] ;
 wire \alu.adder.cla_low.P_local[3] ;
 wire \alu.subtracter.B[0] ;
 wire \alu.subtracter.B[1] ;
 wire \alu.subtracter.B[2] ;
 wire \alu.subtracter.B[3] ;
 wire \alu.subtracter.B[4] ;
 wire \alu.subtracter.B[5] ;
 wire \alu.subtracter.B[6] ;
 wire \alu.subtracter.B[7] ;
 wire \alu.subtracter.cla_high.G_local[0] ;
 wire \alu.subtracter.cla_high.G_local[1] ;
 wire \alu.subtracter.cla_high.G_local[2] ;
 wire \alu.subtracter.cla_high.G_local[3] ;
 wire \alu.subtracter.cla_low.G_local[0] ;
 wire \alu.subtracter.cla_low.G_local[1] ;
 wire \alu.subtracter.cla_low.G_local[2] ;
 wire \alu.subtracter.cla_low.G_local[3] ;
 wire \alu.subtracter.cla_low.P_local[1] ;
 wire \alu.subtracter.cla_low.P_local[2] ;
 wire net16;
 wire net17;
 wire net18;
 wire net19;
 wire net20;
 wire net21;
 wire net22;
 wire net23;
 wire net24;
 wire net25;
 wire net26;
 wire net27;
 wire net28;
 wire net29;
 wire net30;
 wire net31;
 wire net32;

 sky130_fd_sc_hd__dfrtp_1 \A[0]$_DFFE_PN0P_  (.D(_031_),
    .Q(\A[0] ),
    .RESET_B(net16),
    .CLK(clknet_1_0__leaf_clk));
 sky130_fd_sc_hd__dfrtp_1 \A[1]$_DFFE_PN0P_  (.D(_030_),
    .Q(\A[1] ),
    .RESET_B(net16),
    .CLK(clknet_1_0__leaf_clk));
 sky130_fd_sc_hd__dfrtp_1 \A[2]$_DFFE_PN0P_  (.D(_029_),
    .Q(\A[2] ),
    .RESET_B(net16),
    .CLK(clknet_1_0__leaf_clk));
 sky130_fd_sc_hd__dfrtp_1 \A[3]$_DFFE_PN0P_  (.D(_028_),
    .Q(\A[3] ),
    .RESET_B(net16),
    .CLK(clknet_1_0__leaf_clk));
 sky130_fd_sc_hd__dfrtp_1 \A[4]$_DFFE_PN0P_  (.D(_027_),
    .Q(\A[4] ),
    .RESET_B(net16),
    .CLK(clknet_1_1__leaf_clk));
 sky130_fd_sc_hd__dfrtp_1 \A[5]$_DFFE_PN0P_  (.D(_026_),
    .Q(\A[5] ),
    .RESET_B(net16),
    .CLK(clknet_1_1__leaf_clk));
 sky130_fd_sc_hd__dfrtp_1 \A[6]$_DFFE_PN0P_  (.D(_025_),
    .Q(\A[6] ),
    .RESET_B(net16),
    .CLK(clknet_1_1__leaf_clk));
 sky130_fd_sc_hd__dfrtp_1 \A[7]$_DFFE_PN0P_  (.D(_040_),
    .Q(\A[7] ),
    .RESET_B(net16),
    .CLK(clknet_1_1__leaf_clk));
 sky130_fd_sc_hd__dfrtp_1 \B[0]$_DFFE_PN0P_  (.D(_038_),
    .Q(\B[0] ),
    .RESET_B(net16),
    .CLK(clknet_1_0__leaf_clk));
 sky130_fd_sc_hd__dfrtp_1 \B[1]$_DFFE_PN0P_  (.D(_037_),
    .Q(\B[1] ),
    .RESET_B(net16),
    .CLK(clknet_1_0__leaf_clk));
 sky130_fd_sc_hd__dfrtp_1 \B[2]$_DFFE_PN0P_  (.D(_036_),
    .Q(\B[2] ),
    .RESET_B(net16),
    .CLK(clknet_1_0__leaf_clk));
 sky130_fd_sc_hd__dfrtp_1 \B[3]$_DFFE_PN0P_  (.D(_035_),
    .Q(\B[3] ),
    .RESET_B(net16),
    .CLK(clknet_1_0__leaf_clk));
 sky130_fd_sc_hd__dfrtp_1 \B[4]$_DFFE_PN0P_  (.D(_034_),
    .Q(\B[4] ),
    .RESET_B(net16),
    .CLK(clknet_1_0__leaf_clk));
 sky130_fd_sc_hd__dfrtp_1 \B[5]$_DFFE_PN0P_  (.D(_033_),
    .Q(\B[5] ),
    .RESET_B(net16),
    .CLK(clknet_1_1__leaf_clk));
 sky130_fd_sc_hd__dfrtp_1 \B[6]$_DFFE_PN0P_  (.D(_032_),
    .Q(\B[6] ),
    .RESET_B(net16),
    .CLK(clknet_1_1__leaf_clk));
 sky130_fd_sc_hd__dfrtp_1 \B[7]$_DFFE_PN0P_  (.D(_039_),
    .Q(\B[7] ),
    .RESET_B(net16),
    .CLK(clknet_1_1__leaf_clk));
 sky130_fd_sc_hd__inv_1 _197_ (.A(\A[2] ),
    .Y(_008_));
 sky130_fd_sc_hd__inv_1 _198_ (.A(\B[0] ),
    .Y(\alu.subtracter.B[0] ));
 sky130_fd_sc_hd__nor2_1 _200_ (.A(\alu.adder.cla_high.G_local[1] ),
    .B(net20),
    .Y(_109_));
 sky130_fd_sc_hd__a21oi_1 _201_ (.A1(_016_),
    .A2(net20),
    .B1(_109_),
    .Y(_110_));
 sky130_fd_sc_hd__mux2i_1 _202_ (.A0(\alu.adder.Sum[5] ),
    .A1(\A[4] ),
    .S(net22),
    .Y(_111_));
 sky130_fd_sc_hd__nor3_1 _203_ (.A(net20),
    .B(net21),
    .C(_111_),
    .Y(_112_));
 sky130_fd_sc_hd__nor2b_1 _204_ (.A(net22),
    .B_N(_004_),
    .Y(_113_));
 sky130_fd_sc_hd__nor3_1 _205_ (.A(_059_),
    .B(_100_),
    .C(_113_),
    .Y(_114_));
 sky130_fd_sc_hd__a211oi_1 _206_ (.A1(_060_),
    .A2(_110_),
    .B1(_112_),
    .C1(_114_),
    .Y(_115_));
 sky130_fd_sc_hd__nor2_1 _207_ (.A(\alu.adder.cla_high.G_local[2] ),
    .B(net20),
    .Y(_116_));
 sky130_fd_sc_hd__a21oi_1 _208_ (.A1(net20),
    .A2(_015_),
    .B1(_116_),
    .Y(_117_));
 sky130_fd_sc_hd__nand2_1 _209_ (.A(\A[7] ),
    .B(net22),
    .Y(_118_));
 sky130_fd_sc_hd__nand2_1 _210_ (.A(\A[7] ),
    .B(_043_),
    .Y(_045_));
 sky130_fd_sc_hd__o21ai_0 _211_ (.A1(net22),
    .A2(_002_),
    .B1(_118_),
    .Y(_119_));
 sky130_fd_sc_hd__nor2_1 _212_ (.A(_069_),
    .B(net21),
    .Y(_120_));
 sky130_fd_sc_hd__mux2i_1 _213_ (.A0(\alu.adder.Sum[6] ),
    .A1(\A[5] ),
    .S(net22),
    .Y(_121_));
 sky130_fd_sc_hd__nor3_1 _214_ (.A(net20),
    .B(net21),
    .C(_121_),
    .Y(_122_));
 sky130_fd_sc_hd__a221oi_1 _215_ (.A1(_060_),
    .A2(_117_),
    .B1(_119_),
    .B2(_120_),
    .C1(_122_),
    .Y(_123_));
 sky130_fd_sc_hd__xor2_1 _216_ (.A(\alu.adder.cla_low.P_local[3] ),
    .B(_009_),
    .X(_124_));
 sky130_fd_sc_hd__a2bb2oi_1 _217_ (.A1_N(net20),
    .A2_N(_085_),
    .B1(_124_),
    .B2(_088_),
    .Y(_125_));
 sky130_fd_sc_hd__and3b_1 _218_ (.A_N(net21),
    .B(net22),
    .C(\A[4] ),
    .X(_126_));
 sky130_fd_sc_hd__nor3b_1 _219_ (.A(_024_),
    .B(net22),
    .C_N(net21),
    .Y(_127_));
 sky130_fd_sc_hd__o21ai_0 _220_ (.A1(_126_),
    .A2(_127_),
    .B1(net20),
    .Y(_128_));
 sky130_fd_sc_hd__o21ai_0 _221_ (.A1(_000_),
    .A2(_043_),
    .B1(_045_),
    .Y(_040_));
 sky130_fd_sc_hd__xor2_1 _222_ (.A(\alu.adder.cla_low.P_local[3] ),
    .B(\alu.adder.cla_low.C[3] ),
    .X(_129_));
 sky130_fd_sc_hd__nand2b_1 _223_ (.A_N(\alu.adder.cla_low.G_local[3] ),
    .B(net21),
    .Y(_130_));
 sky130_fd_sc_hd__nor2_1 _224_ (.A(net20),
    .B(net22),
    .Y(_131_));
 sky130_fd_sc_hd__o211ai_1 _225_ (.A1(net21),
    .A2(_129_),
    .B1(_130_),
    .C1(_131_),
    .Y(_132_));
 sky130_fd_sc_hd__o211a_1 _226_ (.A1(net21),
    .A2(_125_),
    .B1(_128_),
    .C1(_132_),
    .X(_133_));
 sky130_fd_sc_hd__nor2b_1 _227_ (.A(_014_),
    .B_N(net20),
    .Y(_134_));
 sky130_fd_sc_hd__a21oi_1 _228_ (.A1(\alu.adder.cla_low.C[1] ),
    .A2(_069_),
    .B1(_134_),
    .Y(_135_));
 sky130_fd_sc_hd__nor2_1 _229_ (.A(\alu.adder.Sum[0] ),
    .B(net21),
    .Y(_136_));
 sky130_fd_sc_hd__a211o_2 _230_ (.A1(net21),
    .A2(_135_),
    .B1(_136_),
    .C1(net22),
    .X(_137_));
 sky130_fd_sc_hd__nand4_1 _231_ (.A(_115_),
    .B(_123_),
    .C(_133_),
    .D(_137_),
    .Y(_138_));
 sky130_fd_sc_hd__inv_1 _232_ (.A(\B[6] ),
    .Y(\alu.subtracter.B[6] ));
 sky130_fd_sc_hd__nor2_1 _233_ (.A(net23),
    .B(_093_),
    .Y(_139_));
 sky130_fd_sc_hd__o32a_2 _234_ (.A1(_069_),
    .A2(_011_),
    .A3(_139_),
    .B1(_137_),
    .B2(net23),
    .X(_140_));
 sky130_fd_sc_hd__o32ai_2 _235_ (.A1(_084_),
    .A2(_108_),
    .A3(_138_),
    .B1(_140_),
    .B2(net24),
    .Y(net25));
 sky130_fd_sc_hd__nand2_1 _236_ (.A(\A[2] ),
    .B(net20),
    .Y(_141_));
 sky130_fd_sc_hd__o211ai_1 _237_ (.A1(_013_),
    .A2(net20),
    .B1(_141_),
    .C1(net23),
    .Y(_142_));
 sky130_fd_sc_hd__o211ai_1 _238_ (.A1(net23),
    .A2(_091_),
    .B1(_142_),
    .C1(_070_),
    .Y(_143_));
 sky130_fd_sc_hd__o21ai_0 _239_ (.A1(_070_),
    .A2(_068_),
    .B1(_143_),
    .Y(net26));
 sky130_fd_sc_hd__or4_1 _240_ (.A(net20),
    .B(_070_),
    .C(net22),
    .D(net21),
    .X(_144_));
 sky130_fd_sc_hd__and4_1 _241_ (.A(\alu.adder.cla_high.P_local[1] ),
    .B(\alu.adder.cla_high.P_local[3] ),
    .C(\alu.adder.cla_high.P_local[0] ),
    .D(\alu.adder.cla_high.P_local[2] ),
    .X(_145_));
 sky130_fd_sc_hd__a21o_1 _242_ (.A1(\alu.adder.cla_high.G_local[0] ),
    .A2(\alu.adder.cla_high.P_local[1] ),
    .B1(\alu.adder.cla_high.G_local[1] ),
    .X(_146_));
 sky130_fd_sc_hd__nand2_1 _243_ (.A(net18),
    .B(net19),
    .Y(_046_));
 sky130_fd_sc_hd__a21o_1 _244_ (.A1(\alu.adder.cla_high.P_local[2] ),
    .A2(_146_),
    .B1(\alu.adder.cla_high.G_local[2] ),
    .X(_147_));
 sky130_fd_sc_hd__a221oi_1 _245_ (.A1(\alu.adder.C4 ),
    .A2(_145_),
    .B1(_147_),
    .B2(\alu.adder.cla_high.P_local[3] ),
    .C1(\alu.adder.cla_high.G_local[3] ),
    .Y(_148_));
 sky130_fd_sc_hd__nand2_1 _246_ (.A(net20),
    .B(\A[3] ),
    .Y(_149_));
 sky130_fd_sc_hd__o211ai_1 _247_ (.A1(net20),
    .A2(_011_),
    .B1(_149_),
    .C1(net23),
    .Y(_150_));
 sky130_fd_sc_hd__o211ai_1 _248_ (.A1(net23),
    .A2(_107_),
    .B1(_150_),
    .C1(_070_),
    .Y(_151_));
 sky130_fd_sc_hd__nand2b_1 _249_ (.A_N(\alu.subtracter.cla_low.G_local[0] ),
    .B(\alu.adder.Sum[0] ),
    .Y(_152_));
 sky130_fd_sc_hd__a2111oi_0 _250_ (.A1(\alu.subtracter.cla_low.P_local[1] ),
    .A2(_152_),
    .B1(\alu.subtracter.cla_low.G_local[2] ),
    .C1(\alu.subtracter.cla_low.G_local[3] ),
    .D1(\alu.subtracter.cla_low.G_local[1] ),
    .Y(_153_));
 sky130_fd_sc_hd__nand2b_1 _251_ (.A_N(\alu.subtracter.cla_low.G_local[3] ),
    .B(\alu.adder.cla_low.P_local[3] ),
    .Y(_154_));
 sky130_fd_sc_hd__o31ai_1 _252_ (.A1(\alu.subtracter.cla_low.G_local[3] ),
    .A2(\alu.subtracter.cla_low.G_local[2] ),
    .A3(\alu.subtracter.cla_low.P_local[2] ),
    .B1(_154_),
    .Y(_155_));
 sky130_fd_sc_hd__or4_1 _253_ (.A(\alu.adder.cla_high.P_local[1] ),
    .B(\alu.adder.cla_high.P_local[3] ),
    .C(\alu.adder.cla_high.P_local[0] ),
    .D(\alu.adder.cla_high.P_local[2] ),
    .X(_156_));
 sky130_fd_sc_hd__nor3_1 _255_ (.A(_153_),
    .B(_155_),
    .C(_156_),
    .Y(_157_));
 sky130_fd_sc_hd__inv_1 _256_ (.A(\alu.subtracter.cla_high.G_local[2] ),
    .Y(_158_));
 sky130_fd_sc_hd__nor2b_1 _257_ (.A(\alu.adder.cla_high.P_local[1] ),
    .B_N(\alu.subtracter.cla_high.G_local[0] ),
    .Y(_159_));
 sky130_fd_sc_hd__o21bai_1 _258_ (.A1(\alu.subtracter.cla_high.G_local[1] ),
    .A2(_159_),
    .B1_N(\alu.adder.cla_high.P_local[2] ),
    .Y(_160_));
 sky130_fd_sc_hd__a21oi_1 _259_ (.A1(_158_),
    .A2(_160_),
    .B1(\alu.adder.cla_high.P_local[3] ),
    .Y(_161_));
 sky130_fd_sc_hd__nor2_1 _260_ (.A(_070_),
    .B(net21),
    .Y(_162_));
 sky130_fd_sc_hd__o311ai_1 _261_ (.A1(\alu.subtracter.cla_high.G_local[3] ),
    .A2(_157_),
    .A3(_161_),
    .B1(_088_),
    .C1(_162_),
    .Y(_163_));
 sky130_fd_sc_hd__o211ai_1 _262_ (.A1(_144_),
    .A2(_148_),
    .B1(_151_),
    .C1(_163_),
    .Y(net27));
 sky130_fd_sc_hd__nand2_1 _263_ (.A(net20),
    .B(\A[4] ),
    .Y(_164_));
 sky130_fd_sc_hd__o21ai_0 _264_ (.A1(_008_),
    .A2(net20),
    .B1(_164_),
    .Y(_165_));
 sky130_fd_sc_hd__nand2_1 _265_ (.A(\B[7] ),
    .B(_046_),
    .Y(_048_));
 sky130_fd_sc_hd__nand2_1 _266_ (.A(net23),
    .B(_165_),
    .Y(_166_));
 sky130_fd_sc_hd__o21ai_0 _267_ (.A1(net23),
    .A2(_133_),
    .B1(_166_),
    .Y(_167_));
 sky130_fd_sc_hd__mux2i_1 _268_ (.A0(\alu.adder.cla_high.G_local[3] ),
    .A1(_021_),
    .S(_062_),
    .Y(_168_));
 sky130_fd_sc_hd__o2bb2ai_1 _269_ (.A1_N(_070_),
    .A2_N(_167_),
    .B1(_168_),
    .B2(_144_),
    .Y(net28));
 sky130_fd_sc_hd__inv_1 _270_ (.A(net23),
    .Y(_169_));
 sky130_fd_sc_hd__nor2_1 _271_ (.A(_169_),
    .B(_095_),
    .Y(_170_));
 sky130_fd_sc_hd__nor2_1 _272_ (.A(net23),
    .B(_098_),
    .Y(_171_));
 sky130_fd_sc_hd__nor3_1 _273_ (.A(net24),
    .B(_170_),
    .C(_171_),
    .Y(net29));
 sky130_fd_sc_hd__nand2_1 _274_ (.A(\A[6] ),
    .B(net20),
    .Y(_172_));
 sky130_fd_sc_hd__o211a_1 _275_ (.A1(net20),
    .A2(_005_),
    .B1(_172_),
    .C1(net23),
    .X(_173_));
 sky130_fd_sc_hd__o21ai_0 _276_ (.A1(\alu.subtracter.B[6] ),
    .A2(_046_),
    .B1(_048_),
    .Y(_039_));
 sky130_fd_sc_hd__a211oi_1 _277_ (.A1(_169_),
    .A2(_115_),
    .B1(_173_),
    .C1(net24),
    .Y(net30));
 sky130_fd_sc_hd__nand2_1 _278_ (.A(\A[7] ),
    .B(net20),
    .Y(_174_));
 sky130_fd_sc_hd__o211a_1 _279_ (.A1(net20),
    .A2(_003_),
    .B1(_174_),
    .C1(net23),
    .X(_175_));
 sky130_fd_sc_hd__a211oi_1 _280_ (.A1(_169_),
    .A2(_123_),
    .B1(_175_),
    .C1(net24),
    .Y(net31));
 sky130_fd_sc_hd__or2_2 _281_ (.A(_153_),
    .B(_155_),
    .X(_006_));
 sky130_fd_sc_hd__inv_1 _282_ (.A(\A[7] ),
    .Y(_019_));
 sky130_fd_sc_hd__inv_1 _283_ (.A(\B[7] ),
    .Y(\alu.subtracter.B[7] ));
 sky130_fd_sc_hd__a21o_1 _286_ (.A1(\alu.adder.cla_low.C[1] ),
    .A2(\alu.adder.cla_low.P_local[1] ),
    .B1(\alu.adder.cla_low.G_local[1] ),
    .X(_041_));
 sky130_fd_sc_hd__xor2_1 _293_ (.A(\alu.adder.cla_high.P_local[3] ),
    .B(\alu.adder.cla_high.C[3] ),
    .X(_057_));
 sky130_fd_sc_hd__nor2_1 _294_ (.A(net22),
    .B(_057_),
    .Y(_058_));
 sky130_fd_sc_hd__nor2b_1 _295_ (.A(\A[6] ),
    .B_N(net22),
    .Y(_059_));
 sky130_fd_sc_hd__nor2b_2 _296_ (.A(net22),
    .B_N(net21),
    .Y(_060_));
 sky130_fd_sc_hd__a21o_1 _297_ (.A1(\alu.adder.cla_low.P_local[2] ),
    .A2(_041_),
    .B1(\alu.adder.cla_low.G_local[2] ),
    .X(_042_));
 sky130_fd_sc_hd__nand2_1 _298_ (.A(\alu.adder.cla_high.G_local[3] ),
    .B(_060_),
    .Y(_061_));
 sky130_fd_sc_hd__o31ai_1 _299_ (.A1(net21),
    .A2(_058_),
    .A3(_059_),
    .B1(_061_),
    .Y(_062_));
 sky130_fd_sc_hd__xor2_1 _301_ (.A(\alu.adder.cla_high.P_local[3] ),
    .B(_001_),
    .X(_064_));
 sky130_fd_sc_hd__nand2_1 _302_ (.A(net21),
    .B(_020_),
    .Y(_065_));
 sky130_fd_sc_hd__o21ai_0 _303_ (.A1(net21),
    .A2(_064_),
    .B1(_065_),
    .Y(_066_));
 sky130_fd_sc_hd__o21ai_0 _304_ (.A1(net22),
    .A2(_066_),
    .B1(net20),
    .Y(_067_));
 sky130_fd_sc_hd__o21ai_0 _305_ (.A1(net20),
    .A2(_062_),
    .B1(_067_),
    .Y(_068_));
 sky130_fd_sc_hd__inv_1 _306_ (.A(net20),
    .Y(_069_));
 sky130_fd_sc_hd__inv_1 _307_ (.A(net24),
    .Y(_070_));
 sky130_fd_sc_hd__a21o_1 _308_ (.A1(\alu.adder.cla_low.P_local[3] ),
    .A2(_042_),
    .B1(\alu.adder.cla_low.G_local[3] ),
    .X(\alu.adder.C4 ));
 sky130_fd_sc_hd__nand4_1 _309_ (.A(\A[6] ),
    .B(net23),
    .C(_069_),
    .D(_070_),
    .Y(_071_));
 sky130_fd_sc_hd__o31ai_1 _310_ (.A1(net23),
    .A2(net24),
    .A3(_068_),
    .B1(_071_),
    .Y(net32));
 sky130_fd_sc_hd__mux2_2 _311_ (.A0(net17),
    .A1(\B[0] ),
    .S(_046_),
    .X(_038_));
 sky130_fd_sc_hd__nand2_1 _312_ (.A(\B[1] ),
    .B(_046_),
    .Y(_072_));
 sky130_fd_sc_hd__o21ai_0 _313_ (.A1(\alu.subtracter.B[0] ),
    .A2(_046_),
    .B1(_072_),
    .Y(_037_));
 sky130_fd_sc_hd__inv_1 _314_ (.A(\B[1] ),
    .Y(\alu.subtracter.B[1] ));
 sky130_fd_sc_hd__nand2_1 _315_ (.A(\B[2] ),
    .B(_046_),
    .Y(_073_));
 sky130_fd_sc_hd__o21ai_0 _316_ (.A1(\alu.subtracter.B[1] ),
    .A2(_046_),
    .B1(_073_),
    .Y(_036_));
 sky130_fd_sc_hd__inv_1 _317_ (.A(\B[2] ),
    .Y(\alu.subtracter.B[2] ));
 sky130_fd_sc_hd__nand2_1 _318_ (.A(\B[3] ),
    .B(_046_),
    .Y(_074_));
 sky130_fd_sc_hd__inv_1 _319_ (.A(\A[0] ),
    .Y(_013_));
 sky130_fd_sc_hd__o21ai_0 _320_ (.A1(\alu.subtracter.B[2] ),
    .A2(_046_),
    .B1(_074_),
    .Y(_035_));
 sky130_fd_sc_hd__nand2_1 _321_ (.A(\B[4] ),
    .B(_046_),
    .Y(_075_));
 sky130_fd_sc_hd__o21ai_0 _322_ (.A1(\alu.subtracter.B[3] ),
    .A2(_046_),
    .B1(_075_),
    .Y(_034_));
 sky130_fd_sc_hd__nand2_1 _323_ (.A(\B[5] ),
    .B(_046_),
    .Y(_076_));
 sky130_fd_sc_hd__o21ai_0 _324_ (.A1(\alu.subtracter.B[4] ),
    .A2(_046_),
    .B1(_076_),
    .Y(_033_));
 sky130_fd_sc_hd__inv_1 _325_ (.A(\B[5] ),
    .Y(\alu.subtracter.B[5] ));
 sky130_fd_sc_hd__nand2_1 _326_ (.A(\B[6] ),
    .B(_046_),
    .Y(_077_));
 sky130_fd_sc_hd__o21ai_0 _327_ (.A1(\alu.subtracter.B[5] ),
    .A2(_046_),
    .B1(_077_),
    .Y(_032_));
 sky130_fd_sc_hd__mux2_2 _328_ (.A0(net17),
    .A1(\A[0] ),
    .S(_043_),
    .X(_031_));
 sky130_fd_sc_hd__nand2_1 _329_ (.A(\A[1] ),
    .B(_043_),
    .Y(_078_));
 sky130_fd_sc_hd__inv_1 _330_ (.A(\B[4] ),
    .Y(\alu.subtracter.B[4] ));
 sky130_fd_sc_hd__o21ai_0 _331_ (.A1(_013_),
    .A2(_043_),
    .B1(_078_),
    .Y(_030_));
 sky130_fd_sc_hd__inv_1 _332_ (.A(\A[1] ),
    .Y(_011_));
 sky130_fd_sc_hd__nand2_1 _333_ (.A(\A[2] ),
    .B(_043_),
    .Y(_079_));
 sky130_fd_sc_hd__o21ai_0 _334_ (.A1(_011_),
    .A2(_043_),
    .B1(_079_),
    .Y(_029_));
 sky130_fd_sc_hd__nand2_1 _335_ (.A(\A[3] ),
    .B(_043_),
    .Y(_080_));
 sky130_fd_sc_hd__o21ai_0 _336_ (.A1(_008_),
    .A2(_043_),
    .B1(_080_),
    .Y(_028_));
 sky130_fd_sc_hd__inv_1 _337_ (.A(\A[3] ),
    .Y(_023_));
 sky130_fd_sc_hd__nand2_1 _338_ (.A(\A[4] ),
    .B(_043_),
    .Y(_081_));
 sky130_fd_sc_hd__o21ai_0 _339_ (.A1(_023_),
    .A2(_043_),
    .B1(_081_),
    .Y(_027_));
 sky130_fd_sc_hd__inv_1 _340_ (.A(\A[4] ),
    .Y(_005_));
 sky130_fd_sc_hd__inv_1 _341_ (.A(\B[3] ),
    .Y(\alu.subtracter.B[3] ));
 sky130_fd_sc_hd__nand2_1 _342_ (.A(\A[5] ),
    .B(_043_),
    .Y(_082_));
 sky130_fd_sc_hd__o21ai_0 _343_ (.A1(_005_),
    .A2(_043_),
    .B1(_082_),
    .Y(_026_));
 sky130_fd_sc_hd__inv_1 _344_ (.A(\A[5] ),
    .Y(_003_));
 sky130_fd_sc_hd__nand2_1 _345_ (.A(\A[6] ),
    .B(_043_),
    .Y(_083_));
 sky130_fd_sc_hd__o21ai_0 _346_ (.A1(_003_),
    .A2(_043_),
    .B1(_083_),
    .Y(_025_));
 sky130_fd_sc_hd__o21a_1 _347_ (.A1(net20),
    .A2(_062_),
    .B1(_067_),
    .X(_084_));
 sky130_fd_sc_hd__nand2_1 _348_ (.A(\A[2] ),
    .B(net22),
    .Y(_085_));
 sky130_fd_sc_hd__mux2i_1 _349_ (.A0(\alu.adder.Sum[1] ),
    .A1(\A[0] ),
    .S(net22),
    .Y(_086_));
 sky130_fd_sc_hd__mux2_2 _350_ (.A0(_085_),
    .A1(_086_),
    .S(_069_),
    .X(_087_));
 sky130_fd_sc_hd__and2b_1 _351_ (.A_N(net22),
    .B(net20),
    .X(_088_));
 sky130_fd_sc_hd__inv_1 _352_ (.A(\A[6] ),
    .Y(_000_));
 sky130_fd_sc_hd__mux2i_1 _353_ (.A0(_012_),
    .A1(_022_),
    .S(net21),
    .Y(_089_));
 sky130_fd_sc_hd__a32oi_1 _354_ (.A1(\alu.adder.cla_low.G_local[1] ),
    .A2(_069_),
    .A3(_060_),
    .B1(_088_),
    .B2(_089_),
    .Y(_090_));
 sky130_fd_sc_hd__o21ai_1 _355_ (.A1(net21),
    .A2(_087_),
    .B1(_090_),
    .Y(_091_));
 sky130_fd_sc_hd__mux2i_1 _356_ (.A0(_007_),
    .A1(_017_),
    .S(net21),
    .Y(_092_));
 sky130_fd_sc_hd__nor2b_1 _357_ (.A(net21),
    .B_N(net22),
    .Y(_093_));
 sky130_fd_sc_hd__nand2_1 _358_ (.A(net20),
    .B(\A[5] ),
    .Y(_094_));
 sky130_fd_sc_hd__o21ai_0 _359_ (.A1(net20),
    .A2(_023_),
    .B1(_094_),
    .Y(_095_));
 sky130_fd_sc_hd__mux2i_1 _360_ (.A0(\alu.adder.Sum[4] ),
    .A1(\alu.adder.cla_high.G_local[0] ),
    .S(net21),
    .Y(_096_));
 sky130_fd_sc_hd__nor3_1 _361_ (.A(net20),
    .B(net22),
    .C(_096_),
    .Y(_097_));
 sky130_fd_sc_hd__a221o_1 _362_ (.A1(_088_),
    .A2(_092_),
    .B1(_093_),
    .B2(_095_),
    .C1(_097_),
    .X(_098_));
 sky130_fd_sc_hd__nand2b_1 _363_ (.A_N(net18),
    .B(net19),
    .Y(_043_));
 sky130_fd_sc_hd__inv_1 _364_ (.A(net22),
    .Y(_099_));
 sky130_fd_sc_hd__nand2b_1 _365_ (.A_N(net21),
    .B(net20),
    .Y(_100_));
 sky130_fd_sc_hd__o31ai_1 _366_ (.A1(_011_),
    .A2(_099_),
    .A3(_100_),
    .B1(net24),
    .Y(_101_));
 sky130_fd_sc_hd__mux2i_1 _367_ (.A0(_010_),
    .A1(_018_),
    .S(net21),
    .Y(_102_));
 sky130_fd_sc_hd__nand2_1 _368_ (.A(_099_),
    .B(_102_),
    .Y(_103_));
 sky130_fd_sc_hd__nand2_1 _369_ (.A(\A[3] ),
    .B(_093_),
    .Y(_104_));
 sky130_fd_sc_hd__mux2_4 _370_ (.A0(\alu.adder.Sum[2] ),
    .A1(\alu.adder.cla_low.G_local[2] ),
    .S(net21),
    .X(_105_));
 sky130_fd_sc_hd__a221oi_1 _371_ (.A1(\A[1] ),
    .A2(_093_),
    .B1(_105_),
    .B2(_099_),
    .C1(net20),
    .Y(_106_));
 sky130_fd_sc_hd__a31oi_1 _372_ (.A1(net20),
    .A2(_103_),
    .A3(_104_),
    .B1(_106_),
    .Y(_107_));
 sky130_fd_sc_hd__or4_1 _373_ (.A(_091_),
    .B(_098_),
    .C(_101_),
    .D(_107_),
    .X(_108_));
 sky130_fd_sc_hd__fa_1 _374_ (.A(\A[6] ),
    .B(\B[6] ),
    .CIN(\alu.adder.cla_high.C[2] ),
    .COUT(\alu.adder.cla_high.C[3] ),
    .SUM(\alu.adder.Sum[6] ));
 sky130_fd_sc_hd__fa_1 _375_ (.A(\A[5] ),
    .B(\B[5] ),
    .CIN(\alu.adder.cla_high.C[1] ),
    .COUT(\alu.adder.cla_high.C[2] ),
    .SUM(\alu.adder.Sum[5] ));
 sky130_fd_sc_hd__fa_1 _376_ (.A(\A[4] ),
    .B(\B[4] ),
    .CIN(\alu.adder.C4 ),
    .COUT(\alu.adder.cla_high.C[1] ),
    .SUM(\alu.adder.Sum[4] ));
 sky130_fd_sc_hd__fa_1 _377_ (.A(_000_),
    .B(\B[6] ),
    .CIN(_176_),
    .COUT(_001_),
    .SUM(_002_));
 sky130_fd_sc_hd__fa_1 _378_ (.A(_003_),
    .B(\B[5] ),
    .CIN(_177_),
    .COUT(_176_),
    .SUM(_004_));
 sky130_fd_sc_hd__fa_1 _379_ (.A(_005_),
    .B(\B[4] ),
    .CIN(_006_),
    .COUT(_177_),
    .SUM(_007_));
 sky130_fd_sc_hd__fa_1 _380_ (.A(\A[2] ),
    .B(\B[2] ),
    .CIN(\alu.adder.cla_low.C[2] ),
    .COUT(\alu.adder.cla_low.C[3] ),
    .SUM(\alu.adder.Sum[2] ));
 sky130_fd_sc_hd__fa_1 _381_ (.A(\A[1] ),
    .B(\B[1] ),
    .CIN(\alu.adder.cla_low.C[1] ),
    .COUT(\alu.adder.cla_low.C[2] ),
    .SUM(\alu.adder.Sum[1] ));
 sky130_fd_sc_hd__fa_1 _382_ (.A(_008_),
    .B(\B[2] ),
    .CIN(_178_),
    .COUT(_009_),
    .SUM(_010_));
 sky130_fd_sc_hd__fa_1 _383_ (.A(_011_),
    .B(\B[1] ),
    .CIN(_179_),
    .COUT(_178_),
    .SUM(_012_));
 sky130_fd_sc_hd__ha_1 _384_ (.A(\A[2] ),
    .B(\alu.subtracter.B[2] ),
    .COUT(\alu.subtracter.cla_low.G_local[2] ),
    .SUM(\alu.subtracter.cla_low.P_local[2] ));
 sky130_fd_sc_hd__ha_1 _385_ (.A(\A[1] ),
    .B(\alu.subtracter.B[1] ),
    .COUT(\alu.subtracter.cla_low.G_local[1] ),
    .SUM(\alu.subtracter.cla_low.P_local[1] ));
 sky130_fd_sc_hd__ha_1 _386_ (.A(_013_),
    .B(\alu.subtracter.B[0] ),
    .COUT(_014_),
    .SUM(\alu.adder.Sum[0] ));
 sky130_fd_sc_hd__ha_1 _387_ (.A(_013_),
    .B(\B[0] ),
    .COUT(_179_),
    .SUM(_180_));
 sky130_fd_sc_hd__ha_1 _388_ (.A(\A[0] ),
    .B(\alu.subtracter.B[0] ),
    .COUT(\alu.subtracter.cla_low.G_local[0] ),
    .SUM(_181_));
 sky130_fd_sc_hd__ha_1 _389_ (.A(\A[0] ),
    .B(\B[0] ),
    .COUT(\alu.adder.cla_low.C[1] ),
    .SUM(_182_));
 sky130_fd_sc_hd__ha_1 _390_ (.A(_000_),
    .B(\alu.subtracter.B[6] ),
    .COUT(_015_),
    .SUM(\alu.adder.cla_high.P_local[2] ));
 sky130_fd_sc_hd__ha_1 _391_ (.A(\A[6] ),
    .B(\alu.subtracter.B[6] ),
    .COUT(\alu.subtracter.cla_high.G_local[2] ),
    .SUM(_183_));
 sky130_fd_sc_hd__ha_1 _392_ (.A(\A[6] ),
    .B(\B[6] ),
    .COUT(\alu.adder.cla_high.G_local[2] ),
    .SUM(_184_));
 sky130_fd_sc_hd__ha_1 _393_ (.A(_003_),
    .B(\alu.subtracter.B[5] ),
    .COUT(_016_),
    .SUM(\alu.adder.cla_high.P_local[1] ));
 sky130_fd_sc_hd__ha_1 _394_ (.A(\A[5] ),
    .B(\alu.subtracter.B[5] ),
    .COUT(\alu.subtracter.cla_high.G_local[1] ),
    .SUM(_185_));
 sky130_fd_sc_hd__ha_1 _395_ (.A(\A[5] ),
    .B(\B[5] ),
    .COUT(\alu.adder.cla_high.G_local[1] ),
    .SUM(_186_));
 sky130_fd_sc_hd__ha_1 _396_ (.A(_005_),
    .B(\alu.subtracter.B[4] ),
    .COUT(_017_),
    .SUM(\alu.adder.cla_high.P_local[0] ));
 sky130_fd_sc_hd__ha_1 _397_ (.A(\A[4] ),
    .B(\alu.subtracter.B[4] ),
    .COUT(\alu.subtracter.cla_high.G_local[0] ),
    .SUM(_187_));
 sky130_fd_sc_hd__ha_1 _398_ (.A(\A[4] ),
    .B(\B[4] ),
    .COUT(\alu.adder.cla_high.G_local[0] ),
    .SUM(_188_));
 sky130_fd_sc_hd__ha_1 _399_ (.A(_008_),
    .B(\alu.subtracter.B[2] ),
    .COUT(_018_),
    .SUM(\alu.adder.cla_low.P_local[2] ));
 sky130_fd_sc_hd__ha_1 _400_ (.A(\A[2] ),
    .B(\B[2] ),
    .COUT(\alu.adder.cla_low.G_local[2] ),
    .SUM(_189_));
 sky130_fd_sc_hd__ha_1 _401_ (.A(_019_),
    .B(\alu.subtracter.B[7] ),
    .COUT(_020_),
    .SUM(\alu.adder.cla_high.P_local[3] ));
 sky130_fd_sc_hd__ha_1 _402_ (.A(_019_),
    .B(\alu.subtracter.B[7] ),
    .COUT(_021_),
    .SUM(_190_));
 sky130_fd_sc_hd__ha_1 _403_ (.A(\A[7] ),
    .B(\alu.subtracter.B[7] ),
    .COUT(\alu.subtracter.cla_high.G_local[3] ),
    .SUM(_191_));
 sky130_fd_sc_hd__ha_1 _404_ (.A(\A[7] ),
    .B(\B[7] ),
    .COUT(\alu.adder.cla_high.G_local[3] ),
    .SUM(_192_));
 sky130_fd_sc_hd__ha_1 _405_ (.A(_011_),
    .B(\alu.subtracter.B[1] ),
    .COUT(_022_),
    .SUM(\alu.adder.cla_low.P_local[1] ));
 sky130_fd_sc_hd__ha_1 _406_ (.A(\A[1] ),
    .B(\B[1] ),
    .COUT(\alu.adder.cla_low.G_local[1] ),
    .SUM(_193_));
 sky130_fd_sc_hd__ha_1 _407_ (.A(_023_),
    .B(\alu.subtracter.B[3] ),
    .COUT(_024_),
    .SUM(\alu.adder.cla_low.P_local[3] ));
 sky130_fd_sc_hd__ha_1 _408_ (.A(\A[3] ),
    .B(\alu.subtracter.B[3] ),
    .COUT(\alu.subtracter.cla_low.G_local[3] ),
    .SUM(_194_));
 sky130_fd_sc_hd__ha_1 _409_ (.A(\A[3] ),
    .B(\B[3] ),
    .COUT(\alu.adder.cla_low.G_local[3] ),
    .SUM(_195_));
 sky130_fd_sc_hd__conb_1 _411__1 (.LO(uio_oe[0]));
 sky130_fd_sc_hd__conb_1 _412__2 (.LO(uio_oe[1]));
 sky130_fd_sc_hd__conb_1 _413__3 (.LO(uio_oe[2]));
 sky130_fd_sc_hd__conb_1 _414__4 (.LO(uio_oe[3]));
 sky130_fd_sc_hd__conb_1 _415__5 (.LO(uio_oe[4]));
 sky130_fd_sc_hd__conb_1 _416__6 (.LO(uio_oe[5]));
 sky130_fd_sc_hd__conb_1 _417__7 (.LO(uio_oe[6]));
 sky130_fd_sc_hd__conb_1 _418__8 (.LO(uio_oe[7]));
 sky130_fd_sc_hd__conb_1 _419__9 (.LO(uio_out[0]));
 sky130_fd_sc_hd__conb_1 _420__10 (.LO(uio_out[1]));
 sky130_fd_sc_hd__conb_1 _421__11 (.LO(uio_out[2]));
 sky130_fd_sc_hd__conb_1 _422__12 (.LO(uio_out[3]));
 sky130_fd_sc_hd__conb_1 _423__13 (.LO(uio_out[4]));
 sky130_fd_sc_hd__conb_1 _424__14 (.LO(uio_out[5]));
 sky130_fd_sc_hd__conb_1 _425__15 (.LO(uio_out[6]));
 sky130_fd_sc_hd__conb_1 _426__16 (.LO(uio_out[7]));
 sky130_fd_sc_hd__clkbuf_8 clkbuf_0_clk (.A(clk),
    .X(clknet_0_clk));
 sky130_fd_sc_hd__clkbuf_8 clkbuf_1_0__f_clk (.A(clknet_0_clk),
    .X(clknet_1_0__leaf_clk));
 sky130_fd_sc_hd__clkbuf_8 clkbuf_1_1__f_clk (.A(clknet_0_clk),
    .X(clknet_1_1__leaf_clk));
 sky130_fd_sc_hd__clkbuf_8 clkload0 (.A(clknet_1_1__leaf_clk));
 sky130_fd_sc_hd__buf_1 input17 (.A(rst_n),
    .X(net16));
 sky130_fd_sc_hd__buf_1 input18 (.A(ui_in[0]),
    .X(net17));
 sky130_fd_sc_hd__buf_1 input19 (.A(ui_in[1]),
    .X(net18));
 sky130_fd_sc_hd__buf_1 input20 (.A(ui_in[2]),
    .X(net19));
 sky130_fd_sc_hd__buf_1 input21 (.A(ui_in[3]),
    .X(net20));
 sky130_fd_sc_hd__buf_1 input22 (.A(ui_in[4]),
    .X(net21));
 sky130_fd_sc_hd__buf_1 input23 (.A(ui_in[5]),
    .X(net22));
 sky130_fd_sc_hd__buf_1 input24 (.A(ui_in[6]),
    .X(net23));
 sky130_fd_sc_hd__buf_1 input25 (.A(ui_in[7]),
    .X(net24));
 sky130_fd_sc_hd__buf_1 output26 (.A(net25),
    .X(uo_out[0]));
 sky130_fd_sc_hd__buf_1 output27 (.A(net26),
    .X(uo_out[1]));
 sky130_fd_sc_hd__buf_1 output28 (.A(net27),
    .X(uo_out[2]));
 sky130_fd_sc_hd__buf_1 output29 (.A(net28),
    .X(uo_out[3]));
 sky130_fd_sc_hd__buf_1 output30 (.A(net29),
    .X(uo_out[4]));
 sky130_fd_sc_hd__buf_1 output31 (.A(net30),
    .X(uo_out[5]));
 sky130_fd_sc_hd__buf_1 output32 (.A(net31),
    .X(uo_out[6]));
 sky130_fd_sc_hd__buf_1 output33 (.A(net32),
    .X(uo_out[7]));
endmodule
